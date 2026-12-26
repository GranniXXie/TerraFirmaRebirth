package local;

import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.List;
import static local.Reach.*;

/** A load-order-independent snapshot replay. No Minecraft classes or write callbacks. */
public final class RiverCheck {
    private static void check(boolean value, String failure) {
        if (!value) throw new AssertionError(failure);
    }

    public static void main(String[] args) throws Exception {
        List<String> lines = Files.readAllLines(Path.of(args[0]));
        String[] head = lines.getFirst().split(" ");
        int x = Integer.parseInt(head[0]), z = Integer.parseInt(head[1]);
        double dx = Double.parseDouble(head[2]), dz = Double.parseDouble(head[3]);
        int[] data = new int[(H + 1) * P];
        check(lines.size() == 1 + data.length / N, "incomplete snapshot");
        for (int y = 0; y <= H; y++) {
            for (int row = 0; row < N; row++) {
                String s = lines.get(1 + y * N + row);
                check(s.length() == N, "width");
                for (int col = 0; col < N; col++) {
                    int code = s.charAt(col) == '.' ? OUT : Character.digit(s.charAt(col), 32);
                    check(code >= 0 && (y != H || code <= 1), "invalid cell");
                    data[y * P + row * N + col] = code;
                }
            }
        }
        Reach solver = new Reach(x, z, dx, dz, k -> data[k]);
        var plan = solver.solve();
        check(plan != null && plan.steps().size() == 4, "expected four descents");
        var bank = Bank.choose(plan, solver.origin, k -> data[k], k -> data[(H - 1) * P + k] == 1);
        check(bank.issue().equals("ok"), bank.issue());
        check(bank.stones().cardinality() == 3 && bank.atRisk() == 2, "shore stones");
        check(bank.directed() == 792 && bank.shadow().cardinality() == 21, "submerged margin");
        bank.shadow().stream().forEach(q -> check(plan.steps().get(1).full().get(q), "visible margin"));

        int full = 0, lips = 0, extended = 0;
        for (int i = 0; i < plan.steps().size(); i++) {
            var s = plan.steps().get(i);
            var extra = Grade.extend(plan.steps(), i, k -> data[k]).extra();
            int[] levels = new int[P];
            Arrays.fill(levels, 8);
            for (int q : s.pool()) levels[q] = 0;
            for (int q : s.lip()) levels[q] = 1;
            for (int point : extra) {
                int q = point % P, level = point / P;
                check(levels[q] == 8 && level >= 2 && level <= 7, "overlapping water");
                check(data[(i + 1) * P + q] == AIR, "obstructed");
                boolean supported = i == 0 ? data[q] == WATER || river(data[q]) : plan.steps().get(i - 1).full().get(q);
                check(supported, "no receiving water");
                levels[q] = level;
            }
            for (int point : extra) {
                int q = point % P;
                check(levels[q - D[s.axis()]] == levels[q] - 1, "no upstream neighbour");
                for (int d : D) check(levels[q + d] >= levels[q] - 1, "unexpected lateral supply");
            }
            full += s.pool().length;
            lips += s.lip().length;
            extended += extra.length;
            System.out.printf("Y%d  full %d  lip %d  extension %d%n", s.y(), s.pool().length, s.lip().length, extra.length);
        }
        check(full == 1079 && lips == 40 && extended == 176, "changed profile");
        check(new Reach(x, z, dx, dz, k -> OUT).solve() == null, "missing chunks");
        System.out.println("OK: 1295 water cells, 21 submerged buffers, 3 groups of stones.");
    }
}
