RESTIC_DIR = "/opt/restic"
LOG_DIR = f"{RESTIC_DIR}/log"

JOB_NAME = "test_ci"

SCRIPT_NAME = f"backup-{JOB_NAME}.sh"
SCRIPT_PATH = f"{RESTIC_DIR}/{SCRIPT_NAME}"

LOG_FILES = [
    f"{JOB_NAME}-backup-output.log",
    f"{JOB_NAME}-backup-result.log",
    f"{JOB_NAME}-forget-output.log",
    f"{JOB_NAME}-forget-result.log",
]



def test_backup_script_run_and_logs(host):

    cmd = host.run(f"bash {SCRIPT_PATH}")

    assert cmd.rc == 0, (
        f"Expected {SCRIPT_NAME} to succeed, but got rc={cmd.rc}\n"
        f"stdout:\n{cmd.stdout}\nstderr:\n{cmd.stderr}"
    )

    missing = []
    for log_name in LOG_FILES:
        log_path = f"{LOG_DIR}/{log_name}"
        f = host.file(log_path)
        assert f.exists, f"Expected log file {log_path} was not created"
        assert f.is_file, f"{log_path} exists but is not a regular file"
        assert f.size > 0, f"Log file {log_path} is empty"


    assert not missing, f"Expected log files were not created: {missing}"

