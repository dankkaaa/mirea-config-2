"""
Инструмент визуализации графа зависимостей для менеджера пакетов Alpine Linux (apk)
Этап 1: Минимальный прототип с конфигурацией
"""

import argparse
import sys
import os


def validate_url_or_path(value):
    """Валидация URL или пути к файлу"""
    if not value:
        raise ValueError("URL или путь к файлу не может быть пустым")

    # Если это путь к файлу, проверяем его существование только в режиме тестирования
    if not value.startswith(('http://', 'https://')):
        # В режиме тестирования файл должен существовать
        if not os.path.exists(value):
            print(f"Предупреждение: файл '{value}' не найден")

    return value


def validate_depth(value):
    """Валидация максимальной глубины"""
    try:
        depth = int(value)
        if depth < 1:
            raise ValueError("Глубина должна быть положительным числом")
        return depth
    except ValueError as e:
        raise argparse.ArgumentTypeError(f"Некорректное значение глубины: {e}")


def parse_arguments():
    """Парсинг аргументов командной строки"""
    parser = argparse.ArgumentParser(
        description='Инструмент визуализации графа зависимостей для Alpine Linux (apk)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Примеры использования:
  %(prog)s --package alpine-base --repo-url https://dl-cdn.alpinelinux.org/alpine/v3.18/main
  %(prog)s --package A --test-repo test_repo.txt --test-mode --max-depth 3
        '''
    )

    # Обязательные параметры
    parser.add_argument(
        '--package', '-p',
        required=True,
        type=str,
        help='Имя анализируемого пакета'
    )

    parser.add_argument(
        '--repo-url', '-r',
        required=True,
        type=str,
        help='URL-адрес репозитория или путь к файлу тестового репозитория'
    )

    # Опциональные параметры
    parser.add_argument(
        '--test-mode', '-t',
        action='store_true',
        default=False,
        help='Режим работы с тестовым репозиторием'
    )

    parser.add_argument(
        '--output-file', '-o',
        type=str,
        default='dependencies_graph.png',
        help='Имя сгенерированного файла с изображением графа (по умолчанию: dependencies_graph.png)'
    )

    parser.add_argument(
        '--ascii-tree',
        action='store_true',
        default=False,
        help='Режим вывода зависимостей в формате ASCII-дерева'
    )

    parser.add_argument(
        '--max-depth', '-d',
        type=int,
        default=10,
        help='Максимальная глубина анализа зависимостей (по умолчанию: 10)'
    )

    parser.add_argument(
        '--filter', '-f',
        type=str,
        default='',
        help='Подстрока для фильтрации пакетов (пакеты, содержащие эту подстроку, будут исключены)'
    )

    return parser.parse_args()


def validate_arguments(args):
    """Валидация всех аргументов с обработкой ошибок"""
    errors = []

    # Валидация имени пакета
    if not args.package or args.package.strip() == '':
        errors.append("Имя пакета не может быть пустым")

    # Валидация URL/пути репозитория
    try:
        validate_url_or_path(args.repo_url)
    except ValueError as e:
        errors.append(f"Ошибка URL/пути репозитория: {e}")

    # Валидация глубины
    if args.max_depth < 1:
        errors.append(f"Максимальная глубина должна быть >= 1, получено: {args.max_depth}")

    # Валидация имени выходного файла
    if not args.output_file or args.output_file.strip() == '':
        errors.append("Имя выходного файла не может быть пустым")

    # Проверка корректности расширения файла
    valid_extensions = ['.png', '.svg', '.jpg', '.jpeg']
    if not any(args.output_file.lower().endswith(ext) for ext in valid_extensions):
        errors.append(f"Имя выходного файла должно иметь одно из расширений: {', '.join(valid_extensions)}")

    # Если есть ошибки, выводим их и завершаем программу
    if errors:
        print("\nОШИБКИ ВАЛИДАЦИИ:\n")
        for i, error in enumerate(errors, 1):
            print(f"  {i}. {error}")
        print()
        sys.exit(1)


def print_configuration(args):
    """Вывод всех параметров конфигурации в формате ключ-значение"""
    print("=" * 70)
    print("КОНФИГУРАЦИЯ ПРИЛОЖЕНИЯ (Этап 1)")
    print("=" * 70)
    print()

    config = {
        "Имя пакета": args.package,
        "URL репозитория": args.repo_url,
        "Режим тестирования": "Да" if args.test_mode else "Нет",
        "Выходной файл": args.output_file,
        "Режим ASCII-дерева": "Да" if args.ascii_tree else "Нет",
        "Максимальная глубина": args.max_depth,
        "Фильтр пакетов": args.filter if args.filter else "(не установлен)"
    }

    max_key_length = max(len(key) for key in config.keys())

    for key, value in config.items():
        print(f"  {key:<{max_key_length}} : {value}")

    print()
    print("=" * 70)
    print()


def main():
    """Главная функция программы"""
    try:
        # Парсинг аргументов
        args = parse_arguments()

        # Валидация аргументов
        validate_arguments(args)

        # Вывод конфигурации
        print_configuration(args)

        print("Этап 1 завершён успешно!")
        print("Все параметры корректно обработаны и выведены.")
        print()

    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем")
        sys.exit(130)
    except Exception as e:
        print(f"\nКритическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
