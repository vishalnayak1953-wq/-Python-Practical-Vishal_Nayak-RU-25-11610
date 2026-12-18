# Name: Vishal Nayak
# ERP ID / Identifier: RU-25-11610
# Unit: 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / 'server.log'
REPORT_FILE = BASE_DIR / 'report.txt'
AUDIT_FILE = BASE_DIR / 'audit.txt'


def create_sample_log():
    """Create a server log containing more than the required 20 records."""
    sample_lines = [
        '2026-12-18 08:00:01 INFO Server started successfully',
        '2026-12-18 08:01:12 INFO User login successful',
        '2026-12-18 08:02:45 WARNING Disk space is getting low',
        '2026-12-18 08:03:19 INFO Database connection established',
        '2026-12-18 08:04:33 ERROR Database query failed',
        '2026-12-18 08:05:10 INFO Retry started for database query',
        '2026-12-18 08:06:44 INFO Database query completed',
        '2026-12-18 08:07:02 WARNING High memory usage detected',
        '2026-12-18 08:08:27 INFO User profile opened',
        '2026-12-18 08:09:51 INFO File upload completed',
        '2026-12-18 08:10:14 ERROR File upload failed for one request',
        '2026-12-18 08:11:39 INFO Retry completed for file upload',
        '2026-12-18 08:12:05 WARNING Slow response from service',
        '2026-12-18 08:13:28 INFO Service response returned',
        '2026-12-18 08:14:47 INFO User logout successful',
        '2026-12-18 08:15:09 ERROR Authentication token expired',
        '2026-12-18 08:16:22 INFO New authentication token created',
        '2026-12-18 08:17:36 WARNING CPU usage above normal level',
        '2026-12-18 08:18:41 INFO Scheduled backup started',
        '2026-12-18 08:19:55 INFO Scheduled backup completed',
        '2026-12-18 08:20:17 ERROR Network connection interrupted',
        '2026-12-18 08:21:30 INFO Network connection restored',
        '2026-12-18 08:22:46 WARNING Temporary cache limit reached',
        '2026-12-18 08:23:58 INFO Server health check passed',
    ]
    with open(LOG_FILE, 'w', encoding='utf-8') as file:
        file.write('\n'.join(sample_lines) + '\n')


def analyze_log():
    with open(LOG_FILE, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    severity_counts = {'INFO': 0, 'WARNING': 0, 'ERROR': 0}
    words = []
    for line in lines:
        match = re.search(r'\b(INFO|WARNING|ERROR)\b', line)
        if match:
            severity_counts[match.group()] += 1
        words.extend(re.findall(r"[A-Za-z']+", line.lower()))

    all_text = ''.join(lines)
    top_words = Counter(words).most_common(5)
    report_lines = [
        'SERVER LOG ANALYSIS REPORT',
        '=' * 35,
        f'Total lines: {len(lines)}',
        f'Total words: {len(words)}',
        f'Total characters: {len(all_text)}',
        '',
        'Severity counts:',
    ]
    for severity, count in severity_counts.items():
        report_lines.append(f'  {severity}: {count}')
    report_lines.extend(['', 'Top 5 frequent words:'])
    report_lines.extend(f'  {word}: {count}' for word, count in top_words)

    with open(REPORT_FILE, 'w', encoding='utf-8') as file:
        file.write('\n'.join(report_lines) + '\n')

    with open(AUDIT_FILE, 'a', encoding='utf-8') as file:
        file.write(f'Analysis executed at: {datetime.now().isoformat(timespec="seconds")}\n')

    print('\n'.join(report_lines))
    print(f'\nSaved report: {REPORT_FILE.name}')
    print(f'Appended audit entry: {AUDIT_FILE.name}')


if __name__ == '__main__':
    create_sample_log()
    analyze_log()
