def test_restic_binary(host):
    restic = host.file("/usr/local/bin/restic")
    assert restic.is_symlink
    assert restic.is_file          
    assert restic.is_executable
