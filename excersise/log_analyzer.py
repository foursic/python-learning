# Custom Log Analyzer
# Create a function that:
# Reads a .txt log file
# Counts:
# Total lines
# ERROR count
# WARNING count
# Most common error message
# Use:
# File handling
# Dictionaries
# Exception handling
# Extension:
# Return structured output as dictionary.

from typing  import Any
def analyze_log(file_name:str) -> dict[str, Any]:

    total_count = 0
    error_count = 0
    warning_count = 0
    error_message = []
    try:
        with open(file_name, encoding='utf-8') as f:
            for line in f:
                total_count +=1
                if 'ERROR' in line:
                    error_message.append(extract_error_message(line, 'ERROR'))
                    error_count +=1

                elif 'WARNING' in line:
                    warning_count += 1
    except FileNotFoundError:
        print('File not found')
    except Exception:
        print('some run time error')

    return {
        'total_count' : total_count,
        'error_count' : error_count,
        'warning_count': warning_count,
        'error_message': error_message
    }

def extract_error_message(line: str, level: str):
    part = line.split('ERROR', 1)
    return part[1].strip()


print (analyze_log('log.txt'))
