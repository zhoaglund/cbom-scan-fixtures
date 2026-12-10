using System;
using System.Security.Cryptography;
using System.Text;

public static class CryptoSamples
{
    public static void Main()
    {
        byte[] data = Encoding.UTF8.GetBytes("CBOM fixture");

        using (SHA256 sha256 = SHA256.Create())
        {
            sha256.ComputeHash(data);
        }

        using (Aes aes = Aes.Create())
        {
            aes.KeySize = 256;
            aes.Mode = CipherMode.CBC;
            aes.Padding = PaddingMode.PKCS7;
            aes.GenerateKey();
            aes.GenerateIV();

            using (ICryptoTransform encryptor = aes.CreateEncryptor())
            {
                encryptor.TransformFinalBlock(data, 0, data.Length);
            }
        }

        using (RSA rsa = RSA.Create())
        {
            rsa.KeySize = 2048;
            rsa.SignData(data, HashAlgorithmName.SHA256, RSASignaturePadding.Pkcs1);
        }

        Console.WriteLine("CBOM C# sample completed.");
    }
}
