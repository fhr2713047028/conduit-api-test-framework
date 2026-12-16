from jsonschema import validate as jsonschema_validate
from jsonschema import FormatChecker
from jsonschema.exceptions import ValidationError, SchemaError


def validate_schema(response_data, schema):

    try:
        jsonschema_validate(
            instance=response_data,
            schema=schema,
            format_checker=FormatChecker()
        )

    except ValidationError as e:
        raise AssertionError(
            f"接口响应结构校验失败：{e.message}"
        ) from e

    except SchemaError as e:
        raise AssertionError(
            f"JSON Schema定义错误：{e.message}"
        ) from e