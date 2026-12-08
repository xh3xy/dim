from ninja import Schema


class ServerApkLinksSchema(Schema):
    arm64v8a: str
    armeabiv7a: str
    universal: str
    x86_64: str


class ServerPingResponseSchema(Schema):
    res: str
