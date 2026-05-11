import os


VARIABLE_NAME = "TRUSH_ZHENIA"


def main():
    value = os.getenv(VARIABLE_NAME)

    if value is None:
        print(f"Системна змінна {VARIABLE_NAME} відсутня")
    else:
        print(f"{VARIABLE_NAME} = {value}")


if __name__ == "__main__":
    main()
