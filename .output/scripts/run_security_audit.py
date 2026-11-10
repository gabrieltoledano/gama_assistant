import paramiko

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect('gamalabs.net', port=22, username='gamalabs', password='rkFJ9fvQY9G1H2H', timeout=10)

wp = '/usr/bin/php8.1 /home/gamalabs/bin/wp --path=/home/gamalabs/public_html/elfrances'

# Disparar escaneo nativo de GotMLS (Quick scan de core, plugins y temas)
php_gotmls = """
global $gotmls_dir;
$_POST['Scan'] = 'quick';
if (file_exists(WP_PLUGIN_DIR . '/gotmls/safe-load/index.php')) {
    include_once(WP_PLUGIN_DIR . '/gotmls/safe-load/index.php');
}
echo 'GotMLS Safe-Load executed.';
"""
stdin, stdout, stderr = ssh.exec_command(f'{wp} eval "{php_gotmls}"')
print("GotMLS:", stdout.read().decode('utf-8', errors='ignore'))

# Checksums de core y plugins
stdin, stdout, stderr = ssh.exec_command(f"{wp} core verify-checksums")
core_check = stdout.read().decode('utf-8', errors='ignore')
print("Core Checksums:", core_check)

ssh.close()

