import paramiko

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect('gamalabs.net', port=22, username='gamalabs', password='rkFJ9fvQY9G1H2H', timeout=10)

wp = '/usr/bin/php8.1 /home/gamalabs/bin/wp --path=/home/gamalabs/public_html/elfrances'

# 1. Chequear tablas de Wordfence
stdin, stdout, stderr = ssh.exec_command(f"{wp} db query 'SELECT COUNT(*) as total_issues FROM wp_wfissues;'")
print("WF Issues Count:", stdout.read().decode('utf-8', errors='ignore'))

stdin, stdout, stderr = ssh.exec_command(f"{wp} db query 'SELECT type, severity, status FROM wp_wfissues LIMIT 10;'")
print("WF Issues:", stdout.read().decode('utf-8', errors='ignore'))

# 2. Chequear opciones de GotMLS
stdin, stdout, stderr = ssh.exec_command(f"{wp} option list --search=*gotmls*")
print("GotMLS options:", stdout.read().decode('utf-8', errors='ignore'))

# 3. Estado de scans de Wordfence
stdin, stdout, stderr = ssh.exec_command(f"{wp} db query 'SELECT name, val FROM wp_wfconfig WHERE name IN (\"currentStatus\", \"lastScanCompleted\", \"lastScanFailure\", \"scanStage\")'")
print("WF Config:", stdout.read().decode('utf-8', errors='ignore'))

ssh.close()

