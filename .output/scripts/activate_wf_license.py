import paramiko

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect('gamalabs.net', port=22, username='gamalabs', password='rkFJ9fvQY9G1H2H', timeout=10)

wp = '/usr/bin/php8.1 /home/gamalabs/bin/wp --path=/home/gamalabs/public_html/elfrances'

php_code = """
require_once(ABSPATH . 'wp-admin/includes/plugin.php');
if (class_exists('wordfence')) {
    try {
        $apiKey = wfAPI::getNewAPIKey('soporte@gamalabs.net');
        if ($apiKey) {
            wfConfig::set('apiKey', $apiKey);
            echo "SUCCESS_WF_KEY: " . substr($apiKey, 0, 8) . "\\n";
            wfConfig::set('hasInstalled', true);
            wfConfig::set('onboardingAttempt3', wfOnboardingController::ONBOARDING_SKIPPED);
        }
    } catch (Exception $e) {
        echo "ERR_WF: " . $e->getMessage() . "\\n";
    }
}
"""

stdin, stdout, stderr = ssh.exec_command(f"{wp} eval '{php_code}'")
print(stdout.read().decode('utf-8', errors='ignore'))
print(stderr.read().decode('utf-8', errors='ignore'))

ssh.close()

