"""Non-destructive validation at the design-to-solver boundary."""
import json


def validate_record(record):
    if not isinstance(record, dict):
        raise ValueError("Dữ liệu thiết kế phải là object.")
    # Reject NaN/Inf and non-serializable data before creating a CST project.
    # Geometry-specific checks remain in antenna providers and DFM modules.
    json.dumps(record, allow_nan=False)
    return record


def validate_history(commands):
    if not isinstance(commands, (tuple, list)) or not commands:
        raise ValueError("Danh sách lệnh CST trống.")
    for item in commands:
        if (not isinstance(item, (tuple, list)) or len(item) != 2
                or any(not isinstance(x, str) or not x.strip() or "\x00" in x for x in item)):
            raise ValueError("Lệnh history CST không hợp lệ.")
    return commands
