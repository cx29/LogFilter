def read_log_file(filepath):
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
            return [line.strip() for line in lines]
    except Exception as e:
        return [f"[Error] cannot read log file: {e}"]
