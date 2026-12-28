from pathlib import Path
p=Path('examples/cli/Cargo.toml')
s=p.read_text(); s=s.replace('path = "../../isideload"', 'path = "../../isideload", features = ["fs-storage"]'); p.write_text(s)
for p in Path('examples/cli/src').rglob('*.rs'):
    s=p.read_text()
    if 'KeyringStorage' not in s: continue
    s=s.replace('keyring_storage::KeyringStorage', 'fs_storage::FsStorage')
    s=s.replace('KeyringStorage::new(SERVICE_NAME.to_string())', 'FsStorage::new(std::path::PathBuf::from("/data/isidecli"))')
    s=s.replace('KeyringStorage::new("minimal".to_string())', 'FsStorage::new(std::path::PathBuf::from("/data/isidecli"))')
    if 'KeyringStorage' in s: raise Exception(str(p))
    p.write_text(s)
# The upstream CLI opens the default Unix socket, ignoring the configured TCP muxer.
p=Path("examples/cli/src/utils/device.rs")
s=p.read_text(); old="let usbmuxd = UsbmuxdConnection::default().await;"
assert old in s
p.write_text(s.replace(old, "let usbmuxd = UsbmuxdAddr::from_env_var()?.to_socket().await.map(|socket| UsbmuxdConnection::new(Box::new(socket), 0));"))
