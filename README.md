# DIM

A Django-based reimplementation of [Immich](https://github.com/immich-app/immich), pinned to version 3.4.0.

## Why

Mainly personal reasons:

- **Native S3 support**: storing data on S3-compatible storage lets me replicate it across multiple nodes in different locations, so I can lose one or more of them without losing data.
- **Learning Django**: I'm using this project to understand how Django works and how to build real things with it.
- **Learning how Immich is designed**: reimplementing it is the best way to understand it.

## Disclaimer

This project is not affiliated with Immich or FUTO.

## Reimplemented endpoints

Here is a list of what's missing, what works, what is work-in-progress:

<details>
<summary>API Keys (0/7)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /api-keys | getApiKeys | :red_square: |
| POST | /api-keys | createApiKey | :red_square: |
| GET | /api-keys/me | getMyApiKey | :red_square: |
| GET | /api-keys/{id} | getApiKey | :red_square: |
| PUT | /api-keys/{id} | updateApiKeys | :red_square: |
| DELETE | /api-keys/{id} | deleteApiKey | :red_square: |
| POST | /api-keys/{id}/rotate | rotateApiKey | :red_square: |

</details>


<details>
<summary>Activity (0/4)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /activities | getActivities | :red_square: |
| POST | /activities | createActivity | :red_square: |
| GET | /activities/statistics | getActivityStatistics | :red_square: |
| DELETE | /activities/{id} | deleteActivity | :red_square: |

</details>


<details>
<summary>Albums (0/13)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /albums | getAllAlbums | :red_square: |
| POST | /albums | createAlbum | :red_square: |
| PUT | /albums/assets | addAssetsToAlbums | :red_square: |
| GET | /albums/statistics | getAlbumStatistics | :red_square: |
| GET | /albums/{id} | getAlbumInfo | :red_square: |
| DELETE | /albums/{id} | deleteAlbum | :red_square: |
| PATCH | /albums/{id} | updateAlbumInfo | :red_square: |
| PUT | /albums/{id}/assets | addAssetsToAlbum | :red_square: |
| DELETE | /albums/{id}/assets | removeAssetFromAlbum | :red_square: |
| GET | /albums/{id}/map-markers | getAlbumMapMarkers | :red_square: |
| PUT | /albums/{id}/user/{userId} | updateAlbumUser | :red_square: |
| DELETE | /albums/{id}/user/{userId} | removeUserFromAlbum | :red_square: |
| PUT | /albums/{id}/users | addUsersToAlbum | :red_square: |

</details>


<details>
<summary>Asset files (0/4)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /asset-files | searchAssetFiles | :red_square: |
| GET | /asset-files/{id} | getAssetFile | :red_square: |
| DELETE | /asset-files/{id} | deleteAssetFile | :red_square: |
| GET | /asset-files/{id}/download | downloadAssetFile | :red_square: |

</details>


<details>
<summary>Assets (0/26)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| PUT | /assets | updateAssets | :red_square: |
| POST | /assets | uploadAsset | :red_square: |
| DELETE | /assets | deleteAssets | :red_square: |
| POST | /assets/bulk-upload-check | checkBulkUpload | :red_square: |
| PUT | /assets/copy | copyAsset | :red_square: |
| POST | /assets/jobs | runAssetJobs | :red_square: |
| PUT | /assets/metadata | updateBulkAssetMetadata | :red_square: |
| DELETE | /assets/metadata | deleteBulkAssetMetadata | :red_square: |
| GET | /assets/statistics | getAssetStatistics | :red_square: |
| GET | /assets/{id} | getAssetInfo | :red_square: |
| PUT | /assets/{id} | updateAsset | :red_square: |
| GET | /assets/{id}/edits | getAssetEdits | :red_square: |
| PUT | /assets/{id}/edits | editAsset | :red_square: |
| DELETE | /assets/{id}/edits | removeAssetEdits | :red_square: |
| GET | /assets/{id}/metadata | getAssetMetadata | :red_square: |
| PUT | /assets/{id}/metadata | updateAssetMetadata | :red_square: |
| GET | /assets/{id}/metadata/{key} | getAssetMetadataByKey | :red_square: |
| DELETE | /assets/{id}/metadata/{key} | deleteAssetMetadata | :red_square: |
| GET | /assets/{id}/ocr | getAssetOcr | :red_square: |
| GET | /assets/{id}/original | downloadAsset | :red_square: |
| GET | /assets/{id}/thumbnail | viewAsset | :red_square: |
| GET | /assets/{id}/video/playback | playAssetVideo | :red_square: |
| GET | /assets/{id}/video/stream/main.m3u8 | getMainPlaylist | :red_square: |
| DELETE | /assets/{id}/video/stream/{sessionId} | endSession | :red_square: |
| GET | /assets/{id}/video/stream/{sessionId}/{variantIndex}/playlist.m3u8 | getMediaPlaylist | :red_square: |
| GET | /assets/{id}/video/stream/{sessionId}/{variantIndex}/{filename} | getSegment | :red_square: |

</details>


<details>
<summary>Authentication (1/17) (2 WIP/Working)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| POST | /auth/admin-sign-up | signUpAdmin | :green_square: |
| POST | /auth/change-password | changePassword | :red_square: |
| POST | /auth/login | login | :yellow_square: |
| POST | /auth/logout | logout | :yellow_square: |
| PUT | /auth/pin-code | changePinCode | :red_square: |
| POST | /auth/pin-code | setupPinCode | :red_square: |
| DELETE | /auth/pin-code | resetPinCode | :red_square: |
| POST | /auth/session/lock | lockAuthSession | :red_square: |
| POST | /auth/session/unlock | unlockAuthSession | :red_square: |
| GET | /auth/status | getAuthStatus | :red_square: |
| POST | /auth/validateToken | validateAccessToken | :red_square: |
| POST | /oauth/authorize | startOAuth | :red_square: |
| POST | /oauth/backchannel-logout | logoutOAuth | :red_square: |
| POST | /oauth/callback | finishOAuth | :red_square: |
| POST | /oauth/link | linkOAuthAccount | :red_square: |
| GET | /oauth/mobile-redirect | redirectOAuthToMobile | :red_square: |
| POST | /oauth/unlink | unlinkOAuthAccount | :red_square: |

</details>


<details>
<summary>Authentication (admin) (0/1)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| POST | /admin/auth/unlink-all | unlinkAllOAuthAccountsAdmin | :red_square: |

</details>


<details>
<summary>Cluster groups (0/8)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /cluster-groups/requests | getClusterGroupRequests | :red_square: |
| DELETE | /cluster-groups/requests/{id} | deleteClusterGroupRequest | :red_square: |
| POST | /cluster-groups/requests/{id}/accept | acceptClusterGroupRequest | :red_square: |
| POST | /cluster-groups/{id}/leave | leaveClusterGroup | :red_square: |
| POST | /cluster-groups/{id}/regenerate-people | clusterGroupRegeneratePeople | :red_square: |
| GET | /cluster-groups/{id}/requests | getClusterGroupRequestsForGroup | :red_square: |
| PUT | /cluster-groups/{id}/requests | createClusterGroupRequest | :red_square: |
| GET | /cluster-groups/{id}/users | getClusterGroupUsers | :red_square: |
</details>


<details>
<summary>Config (admin) (0/3)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /admin/config | getAdminConfig | :red_square: |
| PUT | /admin/config | updateAdminConfig | :red_square: |
| GET | /admin/config/defaults | getAdminConfigDefaults | :red_square: |

</details>


<details>
<summary>Config (public) (0/2)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /public/config | getPublicConfig | :red_square: |
| GET | /public/config/defaults | getPublicConfigDefaults | :red_square: |

</details>


<details>
<summary>Config (user) (0/2)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /config | getUserConfig | :red_square: |
| GET | /config/defaults | getUserConfigDefaults | :red_square: |

</details>


<details>
<summary>Database Backups (admin) (0/5)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /admin/database-backups | listDatabaseBackups | :red_square: |
| DELETE | /admin/database-backups | deleteDatabaseBackup | :red_square: |
| POST | /admin/database-backups/start-restore | startDatabaseRestoreFlow | :red_square: |
| POST | /admin/database-backups/upload | uploadDatabaseBackup | :red_square: |
| GET | /admin/database-backups/{filename} | downloadDatabaseBackup | :red_square: |

</details>


<details>
<summary>Download (0/2)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| POST | /download/archive | downloadArchive | :red_square: |
| POST | /download/info | getDownloadInfo | :red_square: |

</details>


<details>
<summary>Duplicates (0/4)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /duplicates | getAssetDuplicates | :red_square: |
| DELETE | /duplicates | deleteDuplicates | :red_square: |
| POST | /duplicates/resolve | resolveDuplicates | :red_square: |
| DELETE | /duplicates/{id} | deleteDuplicate | :red_square: |

</details>


<details>
<summary>Faces (0/4)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /faces | getFaces | :red_square: |
| POST | /faces | createFace | :red_square: |
| PUT | /faces/{id} | reassignFacesById | :red_square: |
| DELETE | /faces/{id} | deleteFace | :red_square: |

</details>


<details>
<summary>Jobs (0/3)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /jobs | getQueuesLegacy | :red_square: (**D**) |
| POST | /jobs | createJob | :red_square: |
| PUT | /jobs/{name} | runQueueCommandLegacy | :red_square: (**D**) |

</details>


<details>
<summary>Libraries (0/8)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /libraries | getAllLibraries | :red_square: |
| POST | /libraries | createLibrary | :red_square: |
| GET | /libraries/{id} | getLibrary | :red_square: |
| PUT | /libraries/{id} | updateLibrary | :red_square: |
| DELETE | /libraries/{id} | deleteLibrary | :red_square: |
| POST | /libraries/{id}/scan | scanLibrary | :red_square: |
| GET | /libraries/{id}/statistics | getLibraryStatistics | :red_square: |
| POST | /libraries/{id}/validate | validate | :red_square: |

</details>


<details>
<summary>Maintenance (admin) (0/9)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /admin/integrity/report | getIntegrityReport | :red_square: |
| DELETE | /admin/integrity/report/{id} | deleteIntegrityReport | :red_square: |
| GET | /admin/integrity/report/{id}/file | getIntegrityReportFile | :red_square: |
| GET | /admin/integrity/report/{type}/csv | getIntegrityReportCsv | :red_square: |
| GET | /admin/integrity/summary | getIntegrityReportSummary | :red_square: |
| POST | /admin/maintenance | setMaintenanceMode | :red_square: |
| GET | /admin/maintenance/detect-install | detectPriorInstall | :red_square: |
| POST | /admin/maintenance/login | maintenanceLogin | :red_square: |
| GET | /admin/maintenance/status | getMaintenanceStatus | :red_square: |

</details>


<details>
<summary>Map (0/2)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /map/markers | getMapMarkers | :red_square: |
| GET | /map/reverse-geocode | reverseGeocode | :red_square: |

</details>


<details>
<summary>Memories (0/8)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /memories | searchMemories | :red_square: |
| POST | /memories | createMemory | :red_square: |
| GET | /memories/statistics | memoriesStatistics | :red_square: |
| GET | /memories/{id} | getMemory | :red_square: |
| PUT | /memories/{id} | updateMemory | :red_square: |
| DELETE | /memories/{id} | deleteMemory | :red_square: |
| PUT | /memories/{id}/assets | addMemoryAssets | :red_square: |
| DELETE | /memories/{id}/assets | removeMemoryAssets | :red_square: |

</details>


<details>
<summary>Notifications (0/6)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /notifications | getNotifications | :red_square: |
| PUT | /notifications | updateNotifications | :red_square: |
| DELETE | /notifications | deleteNotifications | :red_square: |
| GET | /notifications/{id} | getNotification | :red_square: |
| PUT | /notifications/{id} | updateNotification | :red_square: |
| DELETE | /notifications/{id} | deleteNotification | :red_square: |

</details>


<details>
<summary>Notifications (admin) (0/3)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| POST | /admin/notifications | createNotification | :red_square: |
| POST | /admin/notifications/templates/{name} | getNotificationTemplateAdmin | :red_square: |
| POST | /admin/notifications/test-email | sendTestEmailAdmin | :red_square: |

</details>


<details>
<summary>Partners (0/5)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /partners | getPartners | :red_square: |
| POST | /partners | createPartner | :red_square: |
| PUT | /partners/{id} | updatePartner | :red_square: |
| POST | /partners/{id} | createPartnerDeprecated | :red_square:  (**D**) |
| DELETE | /partners/{id} | removePartner | :red_square: |

</details>


<details>
<summary>Passkeys (0/8)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /passkeys | searchPasskeys | :red_square: |
| POST | /passkeys/authentication/finish | finishAuthentication | :red_square: |
| POST | /passkeys/authentication/start | startAuthentication | :red_square: |
| POST | /passkeys/registration/finish | finishRegistration | :red_square: |
| POST | /passkeys/registration/start | startRegistration | :red_square: |
| GET | /passkeys/{id} | getPasskey | :red_square: |
| DELETE | /passkeys/{id} | deletePasskey | :red_square: |
| PATCH | /passkeys/{id} | updatePasskey | :red_square: |

</details>


<details>
<summary>People (0/15)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /people | getAllPeople | :red_square: |
| PUT | /people | updatePeople | :red_square: |
| POST | /people | createPerson | :red_square: |
| DELETE | /people | deletePeople | :red_square: |
| POST | /people/merge | mergePeople | :red_square: |
| GET | /people/users | getUsersForPeople | :red_square: |
| PUT | /people/users | upsertPeopleUsers | :red_square: |
| DELETE | /people/users | removeUsersFromPeople | :red_square: |
| GET | /people/{id} | getPerson | :red_square: |
| PUT | /people/{id} | updatePerson | :red_square: |
| DELETE | /people/{id} | deletePerson | :red_square: |
| POST | /people/{id}/merge | mergePersonLegacy | :red_square:  (**D**) |
| PUT | /people/{id}/reassign | reassignFaces | :red_square: |
| GET | /people/{id}/statistics | getPersonStatistics | :red_square: |
| GET | /people/{id}/thumbnail | getPersonThumbnail | :red_square: |

</details>


<details>
<summary>Plugins (0/4)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /plugins | searchPlugins | :red_square: |
| GET | /plugins/methods | searchPluginMethods | :red_square: |
| GET | /plugins/templates | searchPluginTemplates | :red_square: |
| GET | /plugins/{id} | getPlugin | :red_square: |

</details>


<details>
<summary>Queues (0/5)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /queues | getQueues | :red_square: |
| GET | /queues/{name} | getQueue | :red_square: |
| PUT | /queues/{name} | updateQueue | :red_square: |
| GET | /queues/{name}/jobs | getQueueJobs | :red_square: |
| DELETE | /queues/{name}/jobs | emptyQueue | :red_square: |

</details>


<details>
<summary>Search (0/10)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /search/cities | getAssetsByCity | :red_square: |
| GET | /search/explore | getExploreData | :red_square: |
| POST | /search/large-assets | searchLargeAssets | :red_square:  (**D**) |
| POST | /search/metadata | searchAssets | :red_square: |
| GET | /search/person | searchPerson | :red_square: |
| GET | /search/places | searchPlaces | :red_square: |
| POST | /search/random | searchRandom | :red_square: |
| POST | /search/smart | searchSmart | :red_square: |
| POST | /search/statistics | searchAssetStatistics | :red_square: |
| GET | /search/suggestions | getSearchSuggestions | :red_square: |

</details>


<details>
<summary>Server (4/14) (1 WIP/Partially Working)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /server/about | getAboutInfo | :yellow_square: |
| GET | /server/apk-links | getApkLinks | :green_square: |
| GET | /server/config | getServerConfig | :red_square:  (**D**) |
| GET | /server/features | getServerFeatures | :red_square:  (**D**) |
| GET | /server/license | getServerLicense | :red_square: |
| PUT | /server/license | setServerLicense | :red_square: |
| DELETE | /server/license | deleteServerLicense | :red_square: |
| GET | /server/media-types | getSupportedMediaTypes | :green_square: |
| GET | /server/ping | pingServer | :green_square: |
| GET | /server/statistics | getServerStatistics | :red_square: |
| GET | /server/storage | getStorage | :red_square: |
| GET | /server/version | getServerVersion | :green_square: |
| GET | /server/version-check | getVersionCheck | :red_square: |
| GET | /server/version-history | getVersionHistory | :red_square: |

</details>


<details>
<summary>Sessions (0/6)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /sessions | getSessions | :red_square: |
| POST | /sessions | createSession | :red_square: |
| DELETE | /sessions | deleteAllSessions | :red_square: |
| PUT | /sessions/{id} | updateSession | :red_square: |
| DELETE | /sessions/{id} | deleteSession | :red_square: |
| POST | /sessions/{id}/lock | lockSession | :red_square: |

</details>


<details>
<summary>Shared links (0/9)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /shared-links | getAllSharedLinks | :red_square: |
| POST | /shared-links | createSharedLink | :red_square: |
| POST | /shared-links/login | sharedLinkLogin | :red_square: |
| GET | /shared-links/me | getMySharedLink | :red_square: |
| GET | /shared-links/{id} | getSharedLinkById | :red_square: |
| DELETE | /shared-links/{id} | removeSharedLink | :red_square: |
| PATCH | /shared-links/{id} | updateSharedLink | :red_square: |
| PUT | /shared-links/{id}/assets | addSharedLinkAssets | :red_square: |
| DELETE | /shared-links/{id}/assets | removeSharedLinkAssets | :red_square: |

</details>


<details>
<summary>Stacks (0/7)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /stacks | searchStacks | :red_square: |
| POST | /stacks | createStack | :red_square: |
| DELETE | /stacks | deleteStacks | :red_square: |
| GET | /stacks/{id} | getStack | :red_square: |
| PUT | /stacks/{id} | updateStack | :red_square: |
| DELETE | /stacks/{id} | deleteStack | :red_square: |
| DELETE | /stacks/{id}/assets/{assetId} | removeAssetFromStack | :red_square: |

</details>


<details>
<summary>Sync (0/4)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /sync/ack | getSyncAck | :red_square: |
| POST | /sync/ack | sendSyncAck | :red_square: |
| DELETE | /sync/ack | deleteSyncAck | :red_square: |
| POST | /sync/stream | getSyncStream | :red_square: |

</details>


<details>
<summary>System config (0/4)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /system-config | getConfig | :red_square: (**D**) |
| PUT | /system-config | updateConfig | :red_square: (**D**) |
| GET | /system-config/defaults | getConfigDefaults | :red_square: (**D**) |
| GET | /system-config/storage-template-options | getStorageTemplateOptions | :red_square: |

</details>


<details>
<summary>System metadata (0/4)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /system-metadata/admin-onboarding | getAdminOnboarding | :red_square: |
| POST | /system-metadata/admin-onboarding | updateAdminOnboarding | :red_square: |
| GET | /system-metadata/reverse-geocoding-state | getReverseGeocodingState | :red_square: |
| GET | /system-metadata/version-check-state | getVersionCheckState | :red_square: |

</details>


<details>
<summary>Tags (0/9)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /tags | getAllTags | :red_square: |
| PUT | /tags | upsertTags | :red_square: |
| POST | /tags | createTag | :red_square: |
| PUT | /tags/assets | bulkTagAssets | :red_square: |
| GET | /tags/{id} | getTagById | :red_square: |
| PUT | /tags/{id} | updateTag | :red_square: |
| DELETE | /tags/{id} | deleteTag | :red_square: |
| PUT | /tags/{id}/assets | tagAssets | :red_square: |
| DELETE | /tags/{id}/assets | untagAssets | :red_square: |

</details>


<details>
<summary>Timeline (0/2)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /timeline/bucket | getTimeBucket | :red_square: |
| GET | /timeline/buckets | getTimeBuckets | :red_square: |

</details>


<details>
<summary>Trash (0/3)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| POST | /trash/empty | emptyTrash | :red_square: |
| POST | /trash/restore | restoreTrash | :red_square: |
| POST | /trash/restore/assets | restoreAssets | :red_square: |

</details>


<details>
<summary>Users (0/16)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /users | searchUsers | :red_square: |
| GET | /users/me | getMyUser | :red_square: |
| PUT | /users/me | updateMyUser | :red_square: |
| GET | /users/me/calendar-heatmap | getMyCalendarHeatmap | :red_square: |
| GET | /users/me/license | getUserLicense | :red_square: |
| PUT | /users/me/license | setUserLicense | :red_square: |
| DELETE | /users/me/license | deleteUserLicense | :red_square: |
| GET | /users/me/onboarding | getUserOnboarding | :red_square: |
| PUT | /users/me/onboarding | setUserOnboarding | :red_square: |
| DELETE | /users/me/onboarding | deleteUserOnboarding | :red_square: |
| GET | /users/me/preferences | getMyPreferences | :red_square: |
| PUT | /users/me/preferences | updateMyPreferences | :red_square: |
| POST | /users/profile-image | createProfileImage | :red_square: |
| DELETE | /users/profile-image | deleteProfileImage | :red_square: |
| GET | /users/{id} | getUser | :red_square: |
| GET | /users/{id}/profile-image | getProfileImage | :red_square: |

</details>


<details>
<summary>Users (Admin) (0/11)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /admin/users | searchUsersAdmin | :red_square: |
| POST | /admin/users | createUserAdmin | :red_square: |
| GET | /admin/users/{id} | getUserAdmin | :red_square: |
| PUT | /admin/users/{id} | updateUserAdmin | :red_square: |
| DELETE | /admin/users/{id} | deleteUserAdmin | :red_square: |
| GET | /admin/users/{id}/calendar-heatmap | getUserCalendarHeatmapAdmin | :red_square: |
| GET | /admin/users/{id}/preferences | getUserPreferencesAdmin | :red_square: |
| PUT | /admin/users/{id}/preferences | updateUserPreferencesAdmin | :red_square: |
| POST | /admin/users/{id}/restore | restoreUserAdmin | :red_square: |
| GET | /admin/users/{id}/sessions | getUserSessionsAdmin | :red_square: |
| GET | /admin/users/{id}/statistics | getUserStatisticsAdmin | :red_square: |

</details>


<details>
<summary>Views (0/2)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /view/folder | getAssetsByOriginalPath | :red_square: |
| GET | /view/folder/unique-paths | getUniqueOriginalPaths | :red_square: |

</details>


<details>
<summary>Workflows (0/8)</summary>

| Method | Path | Endpoint Name | State |
|--------|------|---------------|-------|
| GET | /workflows | searchWorkflows | :red_square: |
| POST | /workflows | createWorkflow | :red_square: |
| GET | /workflows/triggers | getWorkflowTriggers | :red_square: |
| GET | /workflows/{id} | getWorkflow | :red_square: |
| PUT | /workflows/{id} | updateWorkflow | :red_square: |
| DELETE | /workflows/{id} | deleteWorkflow | :red_square: |
| GET | /workflows/{id}/logs | getWorkflowLogs | :red_square: |
| GET | /workflows/{id}/share | getWorkflowForShare | :red_square: |

</details>

**D** Endpoint is deprecated