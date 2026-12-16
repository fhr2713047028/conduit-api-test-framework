LOGIN_SCHEMA = {
    "type": "object",
    "required": ["user"],
    "properties": {
        "user": {
            "type": "object",
            "required": [
                "email",
                "username",
                "bio",
                "image",
                "token"
            ],
            "properties": {
                "email": {
                    "type": "string",
                    "format": "email"
                },
                "username": {
                    "type": "string",
                    "minLength": 1,
                    "maxLength": 30
                },
                "bio": {
                    "type": "string"
                },
                "image": {
                    "type": "string",
                    "format": "uri"
                },
                "token": {
                    "type": "string",
                    "minLength": 1
                }
            },
            "additionalProperties": False
        }
    },
    "additionalProperties": False
}