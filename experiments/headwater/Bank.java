package local;

import java.util.*;
import java.util.function.IntUnaryOperator;
import java.util.function.IntPredicate;
import static local.Reach.*;

/** A submerged freshwater seam only in the first raised layer. Never changes the visible full surface or Y62. */
public final class Bank {
    public record Choice(BitSet shadow,BitSet stones,int atRisk,int directed,String issue){}
    public static Choice choose(Plan plan,int origin,IntUnaryOperator read,IntPredicate loose){
        var low=plan.steps().getFirst();var next=plan.steps().get(1);
        int axis=(low.axis()+1)&3,left=-999,right=999,risks=0,original=0;
        for(var s:plan.steps())for(int p:s.pool())if(river(read.applyAsInt(p)))original++;
        BitSet shadow=new BitSet(P),stones=new BitSet(P);
        for(int q:low.pool()){
            if(read.applyAsInt(P+q)!=CAN_LOG||!loose.test(P+q))continue;
            stones.set(q);
            int f=read.applyAsInt(q);if(f!=ROCK&&f!=GRAVEL)return new Choice(shadow,stones,risks,original,"loose-not-on-rock");
            int incoming=0;
            for(int d:D)if(low.full().get(q+d)&&river(read.applyAsInt(q+d)))incoming++;
            if(incoming<2)continue;
            risks++;
            int k=projected(q,origin,axis);
            if(k==0)return new Choice(shadow,stones,risks,original,"loose-center");
            if(k<0)left=Math.max(left,k);else right=Math.min(right,k);
        }
        for(int q:low.pool()){
            int k=projected(q,origin,axis);
            if(k>left&&k<right)continue;
            if(!river(read.applyAsInt(q)))continue;
            // Only sub-surface positions. Above the seam the top retains its exact original flow.
            if(!next.full().get(q))return new Choice(shadow,stones,risks,original,"visible-seam");
            shadow.set(q);
        }
        if(shadow.cardinality()*25>original)return new Choice(shadow,stones,risks,original,"broad-seam");
        for(int q=stones.nextSetBit(0);q>=0;q=stones.nextSetBit(q+1)){
            int incoming=0;
            for(int d:D)if(low.full().get(q+d)&&!shadow.get(q+d)&&river(read.applyAsInt(q+d)))incoming++;
            if(incoming>1)return new Choice(shadow,stones,risks,original,"two-neighbors");
        }
        return new Choice(shadow,stones,risks,original,"ok");
    }
}
