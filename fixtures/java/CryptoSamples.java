import java.security.Signature;
import javax.crypto.Cipher;

public class CryptoSamples {
    public static void main(String[] args) throws Exception {
        System.out.println(Cipher.getInstance("AES/GCM/NoPadding"));
        System.out.println(Cipher.getInstance("AES/ECB/PKCS5Padding"));
        System.out.println(Signature.getInstance("SHA256withRSA"));
        System.out.println(Signature.getInstance("Ed25519"));
    }
}
