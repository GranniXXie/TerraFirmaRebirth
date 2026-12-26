package local;
import java.util.*;
import java.util.function.IntUnaryOperator;
import static local.Reach.*;

/**
 * A bounded graded free surface over the original/source receiver only.
 * The natural first row is not written. Additional non-sources follow the usual 1-unit loss.
 */
public final class Grade {
    public record Band(int[] extra,int[] lengths,int stagger){}
    public static Band extend(List<Stage> steps,int index,IntUnaryOperator read){
        Stage s=steps.get(index),lower=index==0?null:steps.get(index-1);
        int off=(s.y()-Y0)*P;
        var level=new byte[P];
        var todo=new int[256];
        int end=0,start=0,left=0,right=0;
        int axis=s.axis(),side=(axis+1)&3,n=s.width();
        for(int q:s.lip()){
            todo[end++]=q;level[q]=1;
            if(river(read.applyAsInt(q))){
                int f=read.applyAsInt(q)-RIVER;
                double drift=advance(f,side);
                if(drift>.05)right++;
                if(drift<-.05)left++;
            }
        }
        // Allow a shorter shoulder against the outside bank. Never extend landward or back toward the source.
        int sign=right>=left?1:-1;
        int[] widths=new int[8];widths[1]=n;
        while(start<end){
            int p=todo[start++],d=level[p]+1;
            if(d>7)continue;
            for(int order:new int[]{axis,side,(axis+3)&3}){
                int q=p+D[order];
                if(q<0||q>=P||x(q)<2||z(q)<2||x(q)>=N-2||z(q)>=N-2||level[q]!=0)continue;
                int along=projected(q,s.middle(),axis),cross=projected(q,s.middle(),side);
                if(along<1||along>6||s.full().get(q))continue;
                int bias=(cross*sign<-n*.26)?2:(cross*sign<0?1:0);
                int limit=7-bias;
                if(Math.abs(cross)>n*.49)limit--;
                if(d>limit||read.applyAsInt(off+q)!=AIR||read.applyAsInt(off+q+P)!=AIR)continue;
                int old=read.applyAsInt(q);
                if(lower==null){if(old!=WATER&&!river(old))continue;}
                else {
                    if(!lower.full().get(q))continue;
                    // No floating plant may occupy the receiving surface or be moved sideways.
                    if(read.applyAsInt(q+P)==FLOAT)continue;
                }
                // Do not let a forward grade touch an unrelated upper source or a waterloggable plant from the side.
                boolean clean=true;
                for(int dd:D){
                    int at=q+dd,k=read.applyAsInt(off+at);
                    if(s.full().get(at)||k==WATER||k==WET||k==OUT||river(k)){clean=false;break;}
                    if(level[at]>0&&level[at]<d-1){clean=false;break;}
                }
                if(!clean||end>=todo.length)continue;
                level[q]=(byte)d;todo[end++]=q;widths[d]++;
            }
        }
        // Remove any isolated shoulder that would have an upstream-facing physical gradient.
        boolean again=true;
        while(again){
            again=false;
            for(int i=n;i<end;i++){
                int q=todo[i],d=level[q];if(d==0)continue;
                boolean fed=false;
                for(int off2:D)if(level[q+off2]==d-1){fed=true;break;}
                int upstream=level[q-D[axis]];
                if(!fed||upstream==0||upstream>=d){level[q]=0;widths[d]--;again=true;}
            }
        }
        int count=0;for(int i=n;i<end;i++)if(level[todo[i]]>1)count++;
        int[] water=new int[count],lengths=new int[n];int at=0;
        for(int i=n;i<end;i++){int q=todo[i];if(level[q]>1)water[at++]=level[q]*P+q;}
        int min=8,max=0;
        for(int i=0;i<n;i++){
            int p=s.lip()[i];int d=1;
            while(d<7&&level[p+D[axis]*d]==d+1)d++;
            lengths[i]=d;min=Math.min(min,d);max=Math.max(max,d);
        }
        return new Band(water,lengths,max-min);
    }
}
