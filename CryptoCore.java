import it.unisa.dia.gas.jpbc.*;
import it.unisa.dia.gas.plaf.jpbc.pairing.PairingFactory;

public class CryptoCore {

    private Pairing pairing;
    private Field G1, GT, Zr;
    private Element g;

    public CryptoCore() {
        pairing = PairingFactory.getPairing("params/a.properties");
        G1 = pairing.getG1();
        GT = pairing.getGT();
        Zr = pairing.getZr();
        g = G1.newRandomElement().getImmutable();
    }

    public long encrypt(int attrNum) {
        long start = System.nanoTime();
        Element s = Zr.newRandomElement();
        Element egg = pairing.pairing(g, g).powZn(s);

        for (int i = 0; i < attrNum; i++) {
            Element r = Zr.newRandomElement();
            Element C1 = g.powZn(r);
            Element C2 = g.powZn(r.add(s));
        }
        return System.nanoTime() - start;
    }

    public long decrypt(int attrNum) {
        long start = System.nanoTime();
        Element K = GT.newOneElement();

        for (int i = 0; i < attrNum; i++) {
            Element a = G1.newRandomElement();
            Element b = G1.newRandomElement();
            K.mul(pairing.pairing(a, b));
        }
        return System.nanoTime() - start;
    }

    public long verify() {
        long start = System.nanoTime();
        Element a = G1.newRandomElement();
        Element b = G1.newRandomElement();
        pairing.pairing(a, b);
        return System.nanoTime() - start;
    }
}