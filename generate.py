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
    package_name="game-service",
    swagger_url="http://185.185.143.231:5051/swagger/Game/swagger.json",
    templates="E:\\PycharmProjects\\1\\register-service\\python"
    )
# "http://5.63.153.31:8085/register/openapi.json"
# http://185.185.143.231:5051/swagger/Game/swagger.json
