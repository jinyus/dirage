## Dirage

This is a simple wrapper around the [age](https://github.com/FiloSottile/age) cli tool to conveniently encrypt and decrypt folders with a password

### Encrypt folder

To encrypt a folder, simply run the following command:

```bash
python3 dirage.py <folder>
```

You will be prompted to enter a password. Once you enter the password, the folder will be encrypted and a new file with the `.age` extension will be created.

### Decrypt folder

To decrypt a folder, simply run the following command:

```bash
python3 dirage.py <age file>
```

You will be prompted to enter the password. Once you enter the password, the folder will be decrypted and the original files will be restored.

> [!NOTE]  
> You must have `age` and `tar` installed to use this script.
