public class NodeExitSimulation {

    private CryptoCore core;

    public NodeExitSimulation(CryptoCore core) {
        this.core = core;
    }

    public double nodeExitTime(int nodeNum, int attrNum) {

        long enc = core.encrypt(attrNum);
        long dec = core.decrypt(attrNum);
        long ver = core.verify();

        long total =
                enc +
                (nodeNum - 1) * dec +
                (nodeNum - 1) * ver;

        return total / 1e6;
    }
}