public class MainExperiment {

    public static void main(String[] args) {

        CryptoCore core = new CryptoCore();

        NodeExitSimulation nodeSim =
                new NodeExitSimulation(core);

        TransactionSimulation txSim =
                new TransactionSimulation(core);

        StorageSimulation storeSim =
                new StorageSimulation();

        System.out.println("===== Node Exit Time =====");

        for (int n = 5; n <= 40; n += 5) {

            double t = nodeSim.nodeExitTime(n, 6);

            System.out.println(
                    "Nodes=" + n +
                    " Time(ms)=" + t);
        }

        System.out.println("\n===== Transaction Latency =====");

        for (int n = 4; n <= 40; n += 4) {

            double t = txSim.latency(n);

            System.out.println(
                    "Nodes=" + n +
                    " Latency(ms)=" + t);
        }

        System.out.println("\n===== Storage Overhead =====");

        for (int r = 1; r <= 20; r++) {

            double s = storeSim.storageCost(r);

            System.out.println(
                    "Redaction=" + r +
                    " Storage=" + s + "MB");
        }
    }
}