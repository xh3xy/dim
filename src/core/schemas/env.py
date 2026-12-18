from ninja import Schema


class BuildMetadataSchema(Schema):
    build: str | None = None
    build_url: str | None = None
    build_image: str | None = None
    build_image_url: str | None = None
    repository: str | None = None
    repository_url: str | None = None
    source_ref: str | None = None
    source_commit: str | None = None
    source_url: str | None = None
    third_party_source_url: str | None = None
    third_party_bug_feature_url: str | None = None
    third_party_documentation_url: str | None = None
    third_party_support_url: str | None = None


class LicensePublicKeySchema(Schema):
    client: str
    server: str


class EnvData(Schema):
    host: str | None = None
    port: int
    # TODO: environment: ImmichEnvironment;
    config_file: str | None = None
    # TODO: log_level?: LogLevel;
    # TODO: log_format?: LogFormat;

    build_metadata: BuildMetadataSchema

    # TODO: what is this?
    # bull: {
    #     config: QueueOptions;
    #     queues: RegisterQueueOptions[];
    # };

    # TODO: and these?
    #   cls: {
    #     config: ClsModuleOptions;
    #   };

    #   helmet: {
    #     config?: HelmetOptions;
    #   };

    # database: {
    #     config: DatabaseConnectionParams;
    #     skipMigrations: boolean;
    #     vectorExtension?: VectorExtension;
    # };

    # licensePublicKey: LicensePublicKeySchema

    # TODO: will do later i guess
    # versionCheck: {
    #     url: string;
    # };

    # network: {
    #     trustedProxies: string[];
    # };

    # otel: OpenTelemetryModuleOptions;

    # resourcePaths: {
    #     lockFile: string;
    #     geodata: {
    #     dateFile: string;
    #     admin1: string;
    #     admin2: string;
    #     cities500: string;
    #     countryInfo: string;
    #     naturalEarthCountriesPath: string;
    #     };
    #     web: {
    #     root: string;
    #     indexHtml: string;
    #     };
    #     corePlugin: string;
    # };

    # redis: RedisOptions;

    # setup: {
    #     allow: boolean;
    # };

    # telemetry: {
    #     apiPort: number;
    #     microservicesPort: number;
    #     metrics: Set<ImmichTelemetry>;
    # };

    # storage: {
    #     ignoreMountCheckErrors: boolean;
    #     mediaLocation: str | None = None
    # };

    # workers: ImmichWorker[];

    # plugins: {
    #     external: {
    #     allow: boolean;
    #     installFolder: str | None = None
    #     };
    # };

    # noColor: boolean;
    # nodeVersion: str | None = None
