public class StorageSimulation {

    public double storageCost(int redactions) {

        double storage = 1.0;
        double meta = 0.002;

        for (int i = 0; i < redactions; i++) {
            storage += meta;
        }

        return storage;
    }
}