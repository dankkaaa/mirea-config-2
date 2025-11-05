import yaml
import sys

REQUIRED_KEYS = [
    "package_name",
    "repository_url",
    "test_mode",
    "version",
    "output_file",
    "max_depth",
    "filter_substring"
]

def load_config(path):
    try:
        with open(path, 'r') as f:
            config = yaml.safe_load(f)
        return config
    except Exception as e:
        print(f"Ошибка при чтении конфигурации: {e}")
        sys.exit(1)

def validate_config(config):
    errors = []
    for key in REQUIRED_KEYS:
        if key not in config:
            errors.append(f"Отсутствует параметр: {key}")
    if not isinstance(config.get("max_depth", None), int):
        errors.append("max_depth должен быть целым числом")
    if errors:
        print("Обнаружены ошибки конфигурации:")
        for err in errors:
            print(f" - {err}")
        sys.exit(1)

def print_config(config):
    print("Конфигурация:")
    for key, value in config.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    config = load_config("config.yaml")
    validate_config(config)
    print_config(config)
