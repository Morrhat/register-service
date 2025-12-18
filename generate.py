from utils import run_command


def generate_api(package_name: str, swagger_url: str, templates: str | None=None) -> None:
    command = [
        "java", "-jar", "openapi-generator-cli-7.17.0.jar",
        "generate", "-i", swagger_url,
         "-g", "python",
         "-o", package_name,
         "-t", templates,
         "--library", "asyncio",
         "--package-name", package_name,
         "--skip-validate-spec",
         ]
    if templates:
        command.extend(["-t", templates])

    run_command(command)

generate_api(
    package_name="register-service",
    swagger_url="http://5.63.153.31:8085/register/openapi.json",
    templates="https://github.com/Morrhat/openapi-generator/tree/02cd1b7ec862663711404cc7471a64c922611f7d/modules/openapi-generator/src/main/resources/python"
    )
# "http://5.63.153.31:8085/register/openapi.json"
