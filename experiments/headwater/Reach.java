package local;

import java.util.*;
import java.util.function.IntUnaryOperator;

/** Algebra over local columns only. No MC calls, path coordinates, terrain edits, or pre-furnished spillways. */
public final class Reach {
    public static final int N=112,P=N*N,Y0=62,H=8,LIMIT=820;
    public static final int AIR=0,ROCK=1,GRAVEL=2,WALL=3,OTHER=4,WATER=5,WET=6,CAN_LOG=7,FLOAT=8,RIVER=16,OUT=127;
    public static final int[] D={1,-N,-1,N},DX={1,0,-1,0},DZ={0,-1,0,1};
    public static boolean river(int code){return code>=RIVER&&code<RIVER+16;}
    public static boolean solid(int code){return code==ROCK||code==GRAVEL||code==WALL;}
    public static int x(int p){return p%N;}
    public static int z(int p){return (p%P)/N;}
    public static int y(int p){return p/P+Y0;}
    public static int id(int x,int y,int z){return (y-Y0)*P+z*N+x;}
    static double advance(int flow,int axis){return Math.cos((flow-4*axis)*Math.PI/8.0);}
    static int projected(int p,int origin,int axis){return DX[axis]*(x(p)-x(origin))+DZ[axis]*(z(p)-z(origin));}
    public record Stage(int y,int axis,int cut,int[] pool,int[] lip,BitSet full,int width,int directed,double dot,int span,int submerged,int floats){
        public int middle(){return lip[lip.length/2];}
        int amount(){return pool.length+lip.length;}
    }
    public record Plan(List<Stage> steps,int total,int score){}
    public final int origin;
    final double vx,vz;
    final IntUnaryOperator read;
    final int[] todo=new int[LIMIT+2],seen=new int[P],edge=new int[26];
    public int tested,bounded,passed,capped,checked;
    public Reach(int ox,int oz,double vx,double vz,IntUnaryOperator read){
        origin=oz*N+ox;
        double n=Math.hypot(vx,vz);this.vx=vx/n;this.vz=vz/n;this.read=read;
    }
    int at(int p){return read.applyAsInt(p);}
    public List<Stage> options(int level){
        List<Stage> r=new ArrayList<>();
        if(!river(at(origin))||!Double.isFinite(vx+vz))return r;
        for(int axis=0;axis<4;axis++){
            if(vx*DX[axis]+vz*DZ[axis]<.15)continue;
            for(int cut=0;cut<=45;cut++){
                Stage s=fill(level,axis,cut);
                if(s!=null){r.add(s);passed++;}
            }
        }
        return r;
    }
    Stage fill(int h,int axis,int cut) {
        int tag=++tested,off=P*(h-Y0),step=D[axis],cross=(axis+1)&3;
        int end=1,first=0,fringe=0,directed=0,logged=0,floats=0,original=0;
        int lo=10000,hi=-10000;double dot=0;
        seen[origin]=tag;todo[0]=origin;
        while(first<end){
            int p=todo[first++];
            if(x(p)<2||z(p)<2||x(p)>N-3||z(p)>N-3)return null;
            int w=at(p+off);
            if(w!=AIR&&w!=CAN_LOG&&w!=FLOAT)return null;
            if(at(p+off+P)!=AIR)return null;
            if(h==63){
                int b=at(p);
                if(!(river(b)||b==WATER||b==WET||b==ROCK||b==GRAVEL))return null;
            }
            if(river(at(p)))original++;
            if(w==CAN_LOG)logged++;
            if(w==FLOAT)floats++;
            for(int d:D){
                int q=p+d;
                if(seen[q]==tag)continue;
                seen[q]=tag;
                int kind=at(q+off);
                if(solid(kind))continue;
                if(projected(q,origin,axis)>cut){
                    if(d!=step||kind!=AIR||at(q+off+P)!=AIR||fringe>=18)return null;
                    int under=at(q+off-P);
                    // The first flowing sheet must end on an existing full source.
                    if(h==63?(!river(under)&&under!=WATER):under!=AIR)return null;
                    if(at(q)==FLOAT||at(q+P)==FLOAT)return null;
                    int t=projected(q,origin,cross);
                    lo=Math.min(lo,t);hi=Math.max(hi,t);
                    int nativeFlow=at(q);
                    if(river(nativeFlow)){
                        double f=advance(nativeFlow-RIVER,axis);
                        if(f<.35)return null;
                        directed++;dot+=f;
                    }
                    edge[fringe++]=q;
                }else{
                    if(end>=LIMIT){capped++;return null;}
                    todo[end++]=q;
                }
            }
        }
        if(fringe<4||directed<4||hi-lo+1!=fringe||end<22||original*2<end||dot/directed<.68)return null;
        int span=0;
        for(int i=0;i<fringe;i++){
            int q=edge[i],exit=q+step;
            int ahead=at(exit+off);
            if(ahead!=AIR&&!solid(ahead))return null;
            for(int d:D)if(d!=-step&&at(q+off+d)!=AIR&&!solid(at(q+off+d)))return null;
            span+=Math.round(Math.hypot(x(q)-x(origin),z(q)-z(origin)));
        }
        span=Math.round((float)span/fringe);
        if(span>48||span<3||(h==63&&span<31))return null;
        int[] lip=new int[fringe];
        for(int i=0;i<fringe;i++)lip[projected(edge[i],origin,cross)-lo]=edge[i];
        // A real downstream lane remains on the original full river for at least three more cells.
        if(h==63){
            int run=0,wide=0;
            for(int p:lip){
                boolean good=true;
                for(int j=0;j<=3;j++){
                    int q=p+j*step;
                    if(!river(at(q))||advance(at(q)-RIVER,axis)<.35||at(q+P)!=AIR){good=false;break;}
                }
                run=good?run+1:0;wide=Math.max(wide,run);
            }
            if(wide<3)return null;
        }
        bounded++;
        BitSet full=new BitSet(P);
        for(int i=0;i<end;i++)full.set(todo[i]);
        return new Stage(h,axis,cut,Arrays.copyOf(todo,end),lip,full,fringe,directed,dot/directed,span,logged,floats);
    }
    boolean fits(Stage low,Stage high){
        checked++;
        if(low.span-high.span<4||low.span-high.span>19)return false;
        if(high.y!=low.y+1)return false;
        for(int q:high.lip){
            if(!low.full.get(q))return false;
            for(int p:low.lip){
                int dx=x(p)-x(q),dz=z(p)-z(q);
                if(dx*dx+dz*dz<16)return false;
            }
        }
        for(int q:high.pool)if(!low.full.get(q)){
            int b=at(q+P*(low.y-Y0));
            if(b!=ROCK&&b!=GRAVEL)return false;
        }
        return true;
    }
    int rating(Stage s){
        return 10000+(int)Math.round(130*s.dot)+3*s.directed-s.submerged*3-s.floats*3-
                Math.abs(s.span-(s.y==63?39:Math.max(5,39-(s.y-63)*9)))*6;
    }
    public Plan solve(List<List<Stage>> levels){
        List<Plan> lower=new ArrayList<>();
        Plan best=null;
        for(var options:levels){
            List<Plan> next=new ArrayList<>();
            for(Stage s:options){
                Plan candidate=null;
                if(s.y==63)candidate=new Plan(List.of(s),s.amount(),rating(s));
                else for(Plan back:lower){
                    if(back.total+s.amount()>1600)continue;
                    Stage last=back.steps.getLast();
                    int score=back.score+rating(s)-Math.abs(last.span-s.span-9)*4;
                    if((candidate==null||score>candidate.score)&&fits(last,s)){
                        var a=new ArrayList<>(back.steps);a.add(s);
                        candidate=new Plan(List.copyOf(a),back.total+s.amount(),score);
                    }
                }
                if(candidate!=null){
                    next.add(candidate);
                    if(candidate.steps.size()>=3&&s.span<=16&&(best==null||candidate.score>best.score))best=candidate;
                }
            }
            lower=next;
        }
        return best;
    }
    public Plan solve(){
        List<List<Stage>> layers=new ArrayList<>();
        for(int y=63;y<=68;y++)layers.add(options(y));
        return solve(layers);
    }
}
