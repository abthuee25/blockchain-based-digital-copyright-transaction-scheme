public class TransactionSimulation {

    private CryptoCore core;

    public TransactionSimulation(CryptoCore core) {
        this.core = core;
    }

    public double latency(int nodeNum) {

        long start = System.nanoTime();

        core.encrypt(10);
        core.verify();

        try {
            Thread.sleep(nodeNum);
        } catch (Exception e) {
        }

        return (System.nanoTime() - start) / 1e6;
    }
}