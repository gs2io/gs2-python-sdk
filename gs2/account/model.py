# Copyright 2016 Game Server Services, Inc. or its affiliates. All Rights
# Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License").
# You may not use this file except in compliance with the License.
# A copy of the License is located at
#
#  http://www.apache.org/licenses/LICENSE-2.0
#
# or in the "license" file accompanying this file. This file is distributed
# on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either
# express or implied. See the License for the specific language governing
# permissions and limitations under the License.

from __future__ import annotations

import re
from typing import *
from gs2 import core


class TransactionSettingV2(core.Gs2Model):
    distributor_namespace_id: str = None
    enable_parallel_execution: bool = None

    def with_distributor_namespace_id(self, distributor_namespace_id: str) -> TransactionSettingV2:
        self.distributor_namespace_id = distributor_namespace_id
        return self

    def with_enable_parallel_execution(self, enable_parallel_execution: bool) -> TransactionSettingV2:
        self.enable_parallel_execution = enable_parallel_execution
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[TransactionSettingV2]:
        if data is None:
            return None
        return TransactionSettingV2()\
            .with_distributor_namespace_id(data.get('distributorNamespaceId'))\
            .with_enable_parallel_execution(data.get('enableParallelExecution'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "distributorNamespaceId": self.distributor_namespace_id,
            "enableParallelExecution": self.enable_parallel_execution,
        }


class TransactionSetting(core.Gs2Model):
    enable_auto_run: bool = None
    enable_atomic_commit: bool = None
    transaction_use_distributor: bool = None
    commit_script_result_in_use_distributor: bool = None
    acquire_action_use_job_queue: bool = None
    enable_sequential_execution: bool = None
    distributor_namespace_id: str = None
    key_id: str = None
    queue_namespace_id: str = None

    def with_enable_auto_run(self, enable_auto_run: bool) -> TransactionSetting:
        self.enable_auto_run = enable_auto_run
        return self

    def with_enable_atomic_commit(self, enable_atomic_commit: bool) -> TransactionSetting:
        self.enable_atomic_commit = enable_atomic_commit
        return self

    def with_transaction_use_distributor(self, transaction_use_distributor: bool) -> TransactionSetting:
        self.transaction_use_distributor = transaction_use_distributor
        return self

    def with_commit_script_result_in_use_distributor(self, commit_script_result_in_use_distributor: bool) -> TransactionSetting:
        self.commit_script_result_in_use_distributor = commit_script_result_in_use_distributor
        return self

    def with_acquire_action_use_job_queue(self, acquire_action_use_job_queue: bool) -> TransactionSetting:
        self.acquire_action_use_job_queue = acquire_action_use_job_queue
        return self

    def with_enable_sequential_execution(self, enable_sequential_execution: bool) -> TransactionSetting:
        self.enable_sequential_execution = enable_sequential_execution
        return self

    def with_distributor_namespace_id(self, distributor_namespace_id: str) -> TransactionSetting:
        self.distributor_namespace_id = distributor_namespace_id
        return self

    def with_key_id(self, key_id: str) -> TransactionSetting:
        self.key_id = key_id
        return self

    def with_queue_namespace_id(self, queue_namespace_id: str) -> TransactionSetting:
        self.queue_namespace_id = queue_namespace_id
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[TransactionSetting]:
        if data is None:
            return None
        return TransactionSetting()\
            .with_enable_auto_run(data.get('enableAutoRun'))\
            .with_enable_atomic_commit(data.get('enableAtomicCommit'))\
            .with_transaction_use_distributor(data.get('transactionUseDistributor'))\
            .with_commit_script_result_in_use_distributor(data.get('commitScriptResultInUseDistributor'))\
            .with_acquire_action_use_job_queue(data.get('acquireActionUseJobQueue'))\
            .with_enable_sequential_execution(data.get('enableSequentialExecution'))\
            .with_distributor_namespace_id(data.get('distributorNamespaceId'))\
            .with_key_id(data.get('keyId'))\
            .with_queue_namespace_id(data.get('queueNamespaceId'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "enableAutoRun": self.enable_auto_run,
            "enableAtomicCommit": self.enable_atomic_commit,
            "transactionUseDistributor": self.transaction_use_distributor,
            "commitScriptResultInUseDistributor": self.commit_script_result_in_use_distributor,
            "acquireActionUseJobQueue": self.acquire_action_use_job_queue,
            "enableSequentialExecution": self.enable_sequential_execution,
            "distributorNamespaceId": self.distributor_namespace_id,
            "keyId": self.key_id,
            "queueNamespaceId": self.queue_namespace_id,
        }


class RevocationSetting(core.Gs2Model):
    revoke_on_delete_take_over: bool = None
    revoke_on_delete_account: bool = None

    def with_revoke_on_delete_take_over(self, revoke_on_delete_take_over: bool) -> RevocationSetting:
        self.revoke_on_delete_take_over = revoke_on_delete_take_over
        return self

    def with_revoke_on_delete_account(self, revoke_on_delete_account: bool) -> RevocationSetting:
        self.revoke_on_delete_account = revoke_on_delete_account
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[RevocationSetting]:
        if data is None:
            return None
        return RevocationSetting()\
            .with_revoke_on_delete_take_over(data.get('revokeOnDeleteTakeOver'))\
            .with_revoke_on_delete_account(data.get('revokeOnDeleteAccount'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "revokeOnDeleteTakeOver": self.revoke_on_delete_take_over,
            "revokeOnDeleteAccount": self.revoke_on_delete_account,
        }


class AccountDeletionSetting(core.Gs2Model):
    grace_period_minutes: int = None
    login_during_grace_period: str = None
    clean_user_data_scope: str = None
    allow_immediate_deletion: bool = None

    def with_grace_period_minutes(self, grace_period_minutes: int) -> AccountDeletionSetting:
        self.grace_period_minutes = grace_period_minutes
        return self

    def with_login_during_grace_period(self, login_during_grace_period: str) -> AccountDeletionSetting:
        self.login_during_grace_period = login_during_grace_period
        return self

    def with_clean_user_data_scope(self, clean_user_data_scope: str) -> AccountDeletionSetting:
        self.clean_user_data_scope = clean_user_data_scope
        return self

    def with_allow_immediate_deletion(self, allow_immediate_deletion: bool) -> AccountDeletionSetting:
        self.allow_immediate_deletion = allow_immediate_deletion
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[AccountDeletionSetting]:
        if data is None:
            return None
        return AccountDeletionSetting()\
            .with_grace_period_minutes(data.get('gracePeriodMinutes'))\
            .with_login_during_grace_period(data.get('loginDuringGracePeriod'))\
            .with_clean_user_data_scope(data.get('cleanUserDataScope'))\
            .with_allow_immediate_deletion(data.get('allowImmediateDeletion'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "gracePeriodMinutes": self.grace_period_minutes,
            "loginDuringGracePeriod": self.login_during_grace_period,
            "cleanUserDataScope": self.clean_user_data_scope,
            "allowImmediateDeletion": self.allow_immediate_deletion,
        }


class LogSetting(core.Gs2Model):
    logging_namespace_id: str = None

    def with_logging_namespace_id(self, logging_namespace_id: str) -> LogSetting:
        self.logging_namespace_id = logging_namespace_id
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[LogSetting]:
        if data is None:
            return None
        return LogSetting()\
            .with_logging_namespace_id(data.get('loggingNamespaceId'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "loggingNamespaceId": self.logging_namespace_id,
        }


class ScriptSetting(core.Gs2Model):
    trigger_script_id: str = None
    done_trigger_target_type: str = None
    done_trigger_script_id: str = None
    done_trigger_queue_namespace_id: str = None

    def with_trigger_script_id(self, trigger_script_id: str) -> ScriptSetting:
        self.trigger_script_id = trigger_script_id
        return self

    def with_done_trigger_target_type(self, done_trigger_target_type: str) -> ScriptSetting:
        self.done_trigger_target_type = done_trigger_target_type
        return self

    def with_done_trigger_script_id(self, done_trigger_script_id: str) -> ScriptSetting:
        self.done_trigger_script_id = done_trigger_script_id
        return self

    def with_done_trigger_queue_namespace_id(self, done_trigger_queue_namespace_id: str) -> ScriptSetting:
        self.done_trigger_queue_namespace_id = done_trigger_queue_namespace_id
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[ScriptSetting]:
        if data is None:
            return None
        return ScriptSetting()\
            .with_trigger_script_id(data.get('triggerScriptId'))\
            .with_done_trigger_target_type(data.get('doneTriggerTargetType'))\
            .with_done_trigger_script_id(data.get('doneTriggerScriptId'))\
            .with_done_trigger_queue_namespace_id(data.get('doneTriggerQueueNamespaceId'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "triggerScriptId": self.trigger_script_id,
            "doneTriggerTargetType": self.done_trigger_target_type,
            "doneTriggerScriptId": self.done_trigger_script_id,
            "doneTriggerQueueNamespaceId": self.done_trigger_queue_namespace_id,
        }


class GitHubCheckoutSetting(core.Gs2Model):
    api_key_id: str = None
    repository_name: str = None
    source_path: str = None
    reference_type: str = None
    commit_hash: str = None
    branch_name: str = None
    tag_name: str = None

    def with_api_key_id(self, api_key_id: str) -> GitHubCheckoutSetting:
        self.api_key_id = api_key_id
        return self

    def with_repository_name(self, repository_name: str) -> GitHubCheckoutSetting:
        self.repository_name = repository_name
        return self

    def with_source_path(self, source_path: str) -> GitHubCheckoutSetting:
        self.source_path = source_path
        return self

    def with_reference_type(self, reference_type: str) -> GitHubCheckoutSetting:
        self.reference_type = reference_type
        return self

    def with_commit_hash(self, commit_hash: str) -> GitHubCheckoutSetting:
        self.commit_hash = commit_hash
        return self

    def with_branch_name(self, branch_name: str) -> GitHubCheckoutSetting:
        self.branch_name = branch_name
        return self

    def with_tag_name(self, tag_name: str) -> GitHubCheckoutSetting:
        self.tag_name = tag_name
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[GitHubCheckoutSetting]:
        if data is None:
            return None
        return GitHubCheckoutSetting()\
            .with_api_key_id(data.get('apiKeyId'))\
            .with_repository_name(data.get('repositoryName'))\
            .with_source_path(data.get('sourcePath'))\
            .with_reference_type(data.get('referenceType'))\
            .with_commit_hash(data.get('commitHash'))\
            .with_branch_name(data.get('branchName'))\
            .with_tag_name(data.get('tagName'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "apiKeyId": self.api_key_id,
            "repositoryName": self.repository_name,
            "sourcePath": self.source_path,
            "referenceType": self.reference_type,
            "commitHash": self.commit_hash,
            "branchName": self.branch_name,
            "tagName": self.tag_name,
        }


class BanStatus(core.Gs2Model):
    name: str = None
    reason: str = None
    release_timestamp: int = None

    def with_name(self, name: str) -> BanStatus:
        self.name = name
        return self

    def with_reason(self, reason: str) -> BanStatus:
        self.reason = reason
        return self

    def with_release_timestamp(self, release_timestamp: int) -> BanStatus:
        self.release_timestamp = release_timestamp
        return self

    @classmethod
    def create_grn(
        cls,
    ):
        return ''.format(
        )

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[BanStatus]:
        if data is None:
            return None
        return BanStatus()\
            .with_name(data.get('name'))\
            .with_reason(data.get('reason'))\
            .with_release_timestamp(data.get('releaseTimestamp'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "reason": self.reason,
            "releaseTimestamp": self.release_timestamp,
        }


class PlatformUser(core.Gs2Model):
    type: int = None
    user_identifier: str = None
    user_id: str = None

    def with_type(self, type: int) -> PlatformUser:
        self.type = type
        return self

    def with_user_identifier(self, user_identifier: str) -> PlatformUser:
        self.user_identifier = user_identifier
        return self

    def with_user_id(self, user_id: str) -> PlatformUser:
        self.user_id = user_id
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[PlatformUser]:
        if data is None:
            return None
        return PlatformUser()\
            .with_type(data.get('type'))\
            .with_user_identifier(data.get('userIdentifier'))\
            .with_user_id(data.get('userId'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "type": self.type,
            "userIdentifier": self.user_identifier,
            "userId": self.user_id,
        }


class ScopeValue(core.Gs2Model):
    key: str = None
    value: str = None

    def with_key(self, key: str) -> ScopeValue:
        self.key = key
        return self

    def with_value(self, value: str) -> ScopeValue:
        self.value = value
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[ScopeValue]:
        if data is None:
            return None
        return ScopeValue()\
            .with_key(data.get('key'))\
            .with_value(data.get('value'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "key": self.key,
            "value": self.value,
        }


class IssuedCodeSetting(core.Gs2Model):
    expires_days: int = None
    max_failed_attempts: int = None
    delete_on_use: bool = None

    def with_expires_days(self, expires_days: int) -> IssuedCodeSetting:
        self.expires_days = expires_days
        return self

    def with_max_failed_attempts(self, max_failed_attempts: int) -> IssuedCodeSetting:
        self.max_failed_attempts = max_failed_attempts
        return self

    def with_delete_on_use(self, delete_on_use: bool) -> IssuedCodeSetting:
        self.delete_on_use = delete_on_use
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[IssuedCodeSetting]:
        if data is None:
            return None
        return IssuedCodeSetting()\
            .with_expires_days(data.get('expiresDays'))\
            .with_max_failed_attempts(data.get('maxFailedAttempts'))\
            .with_delete_on_use(data.get('deleteOnUse'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "expiresDays": self.expires_days,
            "maxFailedAttempts": self.max_failed_attempts,
            "deleteOnUse": self.delete_on_use,
        }


class OpenIdConnectSetting(core.Gs2Model):
    configuration_path: str = None
    client_id: str = None
    allowed_client_ids: List[str] = None
    client_secret: str = None
    apple_team_id: str = None
    apple_key_id: str = None
    apple_private_key_pem: str = None
    done_endpoint_url: str = None
    additional_scope_values: List[ScopeValue] = None
    additional_return_values: List[str] = None

    def with_configuration_path(self, configuration_path: str) -> OpenIdConnectSetting:
        self.configuration_path = configuration_path
        return self

    def with_client_id(self, client_id: str) -> OpenIdConnectSetting:
        self.client_id = client_id
        return self

    def with_allowed_client_ids(self, allowed_client_ids: List[str]) -> OpenIdConnectSetting:
        self.allowed_client_ids = allowed_client_ids
        return self

    def with_client_secret(self, client_secret: str) -> OpenIdConnectSetting:
        self.client_secret = client_secret
        return self

    def with_apple_team_id(self, apple_team_id: str) -> OpenIdConnectSetting:
        self.apple_team_id = apple_team_id
        return self

    def with_apple_key_id(self, apple_key_id: str) -> OpenIdConnectSetting:
        self.apple_key_id = apple_key_id
        return self

    def with_apple_private_key_pem(self, apple_private_key_pem: str) -> OpenIdConnectSetting:
        self.apple_private_key_pem = apple_private_key_pem
        return self

    def with_done_endpoint_url(self, done_endpoint_url: str) -> OpenIdConnectSetting:
        self.done_endpoint_url = done_endpoint_url
        return self

    def with_additional_scope_values(self, additional_scope_values: List[ScopeValue]) -> OpenIdConnectSetting:
        self.additional_scope_values = additional_scope_values
        return self

    def with_additional_return_values(self, additional_return_values: List[str]) -> OpenIdConnectSetting:
        self.additional_return_values = additional_return_values
        return self

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[OpenIdConnectSetting]:
        if data is None:
            return None
        return OpenIdConnectSetting()\
            .with_configuration_path(data.get('configurationPath'))\
            .with_client_id(data.get('clientId'))\
            .with_allowed_client_ids(None if data.get('allowedClientIds') is None else [
                data.get('allowedClientIds')[i]
                for i in range(len(data.get('allowedClientIds')))
            ])\
            .with_client_secret(data.get('clientSecret'))\
            .with_apple_team_id(data.get('appleTeamId'))\
            .with_apple_key_id(data.get('appleKeyId'))\
            .with_apple_private_key_pem(data.get('applePrivateKeyPem'))\
            .with_done_endpoint_url(data.get('doneEndpointUrl'))\
            .with_additional_scope_values(None if data.get('additionalScopeValues') is None else [
                ScopeValue.from_dict(data.get('additionalScopeValues')[i])
                for i in range(len(data.get('additionalScopeValues')))
            ])\
            .with_additional_return_values(None if data.get('additionalReturnValues') is None else [
                data.get('additionalReturnValues')[i]
                for i in range(len(data.get('additionalReturnValues')))
            ])

    def to_dict(self) -> Dict[str, Any]:
        return {
            "configurationPath": self.configuration_path,
            "clientId": self.client_id,
            "allowedClientIds": None if self.allowed_client_ids is None else [
                self.allowed_client_ids[i]
                for i in range(len(self.allowed_client_ids))
            ],
            "clientSecret": self.client_secret,
            "appleTeamId": self.apple_team_id,
            "appleKeyId": self.apple_key_id,
            "applePrivateKeyPem": self.apple_private_key_pem,
            "doneEndpointUrl": self.done_endpoint_url,
            "additionalScopeValues": None if self.additional_scope_values is None else [
                self.additional_scope_values[i].to_dict() if self.additional_scope_values[i] else None
                for i in range(len(self.additional_scope_values))
            ],
            "additionalReturnValues": None if self.additional_return_values is None else [
                self.additional_return_values[i]
                for i in range(len(self.additional_return_values))
            ],
        }


class CurrentModelMaster(core.Gs2Model):
    namespace_id: str = None
    settings: str = None

    def with_namespace_id(self, namespace_id: str) -> CurrentModelMaster:
        self.namespace_id = namespace_id
        return self

    def with_settings(self, settings: str) -> CurrentModelMaster:
        self.settings = settings
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[CurrentModelMaster]:
        if data is None:
            return None
        return CurrentModelMaster()\
            .with_namespace_id(data.get('namespaceId'))\
            .with_settings(data.get('settings'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "namespaceId": self.namespace_id,
            "settings": self.settings,
        }


class TakeOverTypeModelMaster(core.Gs2Model):
    take_over_type_model_id: str = None
    type: int = None
    description: str = None
    metadata: str = None
    take_over_method: str = None
    open_id_connect_setting: OpenIdConnectSetting = None
    issued_code_setting: IssuedCodeSetting = None
    created_at: int = None
    updated_at: int = None
    revision: int = None

    def with_take_over_type_model_id(self, take_over_type_model_id: str) -> TakeOverTypeModelMaster:
        self.take_over_type_model_id = take_over_type_model_id
        return self

    def with_type(self, type: int) -> TakeOverTypeModelMaster:
        self.type = type
        return self

    def with_description(self, description: str) -> TakeOverTypeModelMaster:
        self.description = description
        return self

    def with_metadata(self, metadata: str) -> TakeOverTypeModelMaster:
        self.metadata = metadata
        return self

    def with_take_over_method(self, take_over_method: str) -> TakeOverTypeModelMaster:
        self.take_over_method = take_over_method
        return self

    def with_open_id_connect_setting(self, open_id_connect_setting: OpenIdConnectSetting) -> TakeOverTypeModelMaster:
        self.open_id_connect_setting = open_id_connect_setting
        return self

    def with_issued_code_setting(self, issued_code_setting: IssuedCodeSetting) -> TakeOverTypeModelMaster:
        self.issued_code_setting = issued_code_setting
        return self

    def with_created_at(self, created_at: int) -> TakeOverTypeModelMaster:
        self.created_at = created_at
        return self

    def with_updated_at(self, updated_at: int) -> TakeOverTypeModelMaster:
        self.updated_at = updated_at
        return self

    def with_revision(self, revision: int) -> TakeOverTypeModelMaster:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        _type,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}:model:takeOver:{type}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            Type=_type,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):model:takeOver:(?P<type>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):model:takeOver:(?P<type>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):model:takeOver:(?P<type>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get__type_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):model:takeOver:(?P<type>.+)', grn)
        if match is None:
            return None
        return match.group('_type')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[TakeOverTypeModelMaster]:
        if data is None:
            return None
        return TakeOverTypeModelMaster()\
            .with_take_over_type_model_id(data.get('takeOverTypeModelId'))\
            .with_type(data.get('type'))\
            .with_description(data.get('description'))\
            .with_metadata(data.get('metadata'))\
            .with_take_over_method(data.get('takeOverMethod'))\
            .with_open_id_connect_setting(OpenIdConnectSetting.from_dict(data.get('openIdConnectSetting')))\
            .with_issued_code_setting(IssuedCodeSetting.from_dict(data.get('issuedCodeSetting')))\
            .with_created_at(data.get('createdAt'))\
            .with_updated_at(data.get('updatedAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "takeOverTypeModelId": self.take_over_type_model_id,
            "type": self.type,
            "description": self.description,
            "metadata": self.metadata,
            "takeOverMethod": self.take_over_method,
            "openIdConnectSetting": self.open_id_connect_setting.to_dict() if self.open_id_connect_setting else None,
            "issuedCodeSetting": self.issued_code_setting.to_dict() if self.issued_code_setting else None,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
            "revision": self.revision,
        }


class TakeOverTypeModel(core.Gs2Model):
    take_over_type_model_id: str = None
    type: int = None
    metadata: str = None
    take_over_method: str = None
    open_id_connect_setting: OpenIdConnectSetting = None
    issued_code_setting: IssuedCodeSetting = None

    def with_take_over_type_model_id(self, take_over_type_model_id: str) -> TakeOverTypeModel:
        self.take_over_type_model_id = take_over_type_model_id
        return self

    def with_type(self, type: int) -> TakeOverTypeModel:
        self.type = type
        return self

    def with_metadata(self, metadata: str) -> TakeOverTypeModel:
        self.metadata = metadata
        return self

    def with_take_over_method(self, take_over_method: str) -> TakeOverTypeModel:
        self.take_over_method = take_over_method
        return self

    def with_open_id_connect_setting(self, open_id_connect_setting: OpenIdConnectSetting) -> TakeOverTypeModel:
        self.open_id_connect_setting = open_id_connect_setting
        return self

    def with_issued_code_setting(self, issued_code_setting: IssuedCodeSetting) -> TakeOverTypeModel:
        self.issued_code_setting = issued_code_setting
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        _type,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}:model:takeOver:{type}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            Type=_type,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):model:takeOver:(?P<type>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):model:takeOver:(?P<type>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):model:takeOver:(?P<type>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get__type_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):model:takeOver:(?P<type>.+)', grn)
        if match is None:
            return None
        return match.group('_type')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[TakeOverTypeModel]:
        if data is None:
            return None
        return TakeOverTypeModel()\
            .with_take_over_type_model_id(data.get('takeOverTypeModelId'))\
            .with_type(data.get('type'))\
            .with_metadata(data.get('metadata'))\
            .with_take_over_method(data.get('takeOverMethod'))\
            .with_open_id_connect_setting(OpenIdConnectSetting.from_dict(data.get('openIdConnectSetting')))\
            .with_issued_code_setting(IssuedCodeSetting.from_dict(data.get('issuedCodeSetting')))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "takeOverTypeModelId": self.take_over_type_model_id,
            "type": self.type,
            "metadata": self.metadata,
            "takeOverMethod": self.take_over_method,
            "openIdConnectSetting": self.open_id_connect_setting.to_dict() if self.open_id_connect_setting else None,
            "issuedCodeSetting": self.issued_code_setting.to_dict() if self.issued_code_setting else None,
        }


class RevocationResult(core.Gs2Model):
    revocation_result_id: str = None
    schedule_key: str = None
    user_id: str = None
    type: int = None
    trigger: str = None
    status: str = None
    reason: str = None
    attempts: int = None
    requested_at: int = None
    created_at: int = None
    revision: int = None

    def with_revocation_result_id(self, revocation_result_id: str) -> RevocationResult:
        self.revocation_result_id = revocation_result_id
        return self

    def with_schedule_key(self, schedule_key: str) -> RevocationResult:
        self.schedule_key = schedule_key
        return self

    def with_user_id(self, user_id: str) -> RevocationResult:
        self.user_id = user_id
        return self

    def with_type(self, type: int) -> RevocationResult:
        self.type = type
        return self

    def with_trigger(self, trigger: str) -> RevocationResult:
        self.trigger = trigger
        return self

    def with_status(self, status: str) -> RevocationResult:
        self.status = status
        return self

    def with_reason(self, reason: str) -> RevocationResult:
        self.reason = reason
        return self

    def with_attempts(self, attempts: int) -> RevocationResult:
        self.attempts = attempts
        return self

    def with_requested_at(self, requested_at: int) -> RevocationResult:
        self.requested_at = requested_at
        return self

    def with_created_at(self, created_at: int) -> RevocationResult:
        self.created_at = created_at
        return self

    def with_revision(self, revision: int) -> RevocationResult:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        schedule_key,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}:revocationResult:{scheduleKey}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            scheduleKey=schedule_key,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):revocationResult:(?P<scheduleKey>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):revocationResult:(?P<scheduleKey>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):revocationResult:(?P<scheduleKey>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get_schedule_key_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):revocationResult:(?P<scheduleKey>.+)', grn)
        if match is None:
            return None
        return match.group('schedule_key')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[RevocationResult]:
        if data is None:
            return None
        return RevocationResult()\
            .with_revocation_result_id(data.get('revocationResultId'))\
            .with_schedule_key(data.get('scheduleKey'))\
            .with_user_id(data.get('userId'))\
            .with_type(data.get('type'))\
            .with_trigger(data.get('trigger'))\
            .with_status(data.get('status'))\
            .with_reason(data.get('reason'))\
            .with_attempts(data.get('attempts'))\
            .with_requested_at(data.get('requestedAt'))\
            .with_created_at(data.get('createdAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "revocationResultId": self.revocation_result_id,
            "scheduleKey": self.schedule_key,
            "userId": self.user_id,
            "type": self.type,
            "trigger": self.trigger,
            "status": self.status,
            "reason": self.reason,
            "attempts": self.attempts,
            "requestedAt": self.requested_at,
            "createdAt": self.created_at,
            "revision": self.revision,
        }


class DataOwner(core.Gs2Model):
    data_owner_id: str = None
    user_id: str = None
    name: str = None
    created_at: int = None
    revision: int = None

    def with_data_owner_id(self, data_owner_id: str) -> DataOwner:
        self.data_owner_id = data_owner_id
        return self

    def with_user_id(self, user_id: str) -> DataOwner:
        self.user_id = user_id
        return self

    def with_name(self, name: str) -> DataOwner:
        self.name = name
        return self

    def with_created_at(self, created_at: int) -> DataOwner:
        self.created_at = created_at
        return self

    def with_revision(self, revision: int) -> DataOwner:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        user_id,
        data_owner_name,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}:account:{userId}:dataOwner:{dataOwnerName}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            userId=user_id,
            dataOwnerName=data_owner_name,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+):dataOwner:(?P<dataOwnerName>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+):dataOwner:(?P<dataOwnerName>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+):dataOwner:(?P<dataOwnerName>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get_user_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+):dataOwner:(?P<dataOwnerName>.+)', grn)
        if match is None:
            return None
        return match.group('user_id')

    @classmethod
    def get_data_owner_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+):dataOwner:(?P<dataOwnerName>.+)', grn)
        if match is None:
            return None
        return match.group('data_owner_name')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[DataOwner]:
        if data is None:
            return None
        return DataOwner()\
            .with_data_owner_id(data.get('dataOwnerId'))\
            .with_user_id(data.get('userId'))\
            .with_name(data.get('name'))\
            .with_created_at(data.get('createdAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "dataOwnerId": self.data_owner_id,
            "userId": self.user_id,
            "name": self.name,
            "createdAt": self.created_at,
            "revision": self.revision,
        }


class PlatformId(core.Gs2Model):
    platform_id: str = None
    user_id: str = None
    type: int = None
    user_identifier: str = None
    created_at: int = None
    revision: int = None

    def with_platform_id(self, platform_id: str) -> PlatformId:
        self.platform_id = platform_id
        return self

    def with_user_id(self, user_id: str) -> PlatformId:
        self.user_id = user_id
        return self

    def with_type(self, type: int) -> PlatformId:
        self.type = type
        return self

    def with_user_identifier(self, user_identifier: str) -> PlatformId:
        self.user_identifier = user_identifier
        return self

    def with_created_at(self, created_at: int) -> PlatformId:
        self.created_at = created_at
        return self

    def with_revision(self, revision: int) -> PlatformId:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        _type,
        user_identifier,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}:platformId:{type}:{userIdentifier}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            Type=_type,
            userIdentifier=user_identifier,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):platformId:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):platformId:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):platformId:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get__type_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):platformId:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('_type')

    @classmethod
    def get_user_identifier_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):platformId:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('user_identifier')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[PlatformId]:
        if data is None:
            return None
        return PlatformId()\
            .with_platform_id(data.get('platformId'))\
            .with_user_id(data.get('userId'))\
            .with_type(data.get('type'))\
            .with_user_identifier(data.get('userIdentifier'))\
            .with_created_at(data.get('createdAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "platformId": self.platform_id,
            "userId": self.user_id,
            "type": self.type,
            "userIdentifier": self.user_identifier,
            "createdAt": self.created_at,
            "revision": self.revision,
        }


class TakeOver(core.Gs2Model):
    take_over_id: str = None
    user_id: str = None
    type: int = None
    user_identifier: str = None
    password: str = None
    revocable: bool = None
    created_at: int = None
    expires_at: int = None
    failed_attempts: int = None
    revision: int = None

    def with_take_over_id(self, take_over_id: str) -> TakeOver:
        self.take_over_id = take_over_id
        return self

    def with_user_id(self, user_id: str) -> TakeOver:
        self.user_id = user_id
        return self

    def with_type(self, type: int) -> TakeOver:
        self.type = type
        return self

    def with_user_identifier(self, user_identifier: str) -> TakeOver:
        self.user_identifier = user_identifier
        return self

    def with_password(self, password: str) -> TakeOver:
        self.password = password
        return self

    def with_revocable(self, revocable: bool) -> TakeOver:
        self.revocable = revocable
        return self

    def with_created_at(self, created_at: int) -> TakeOver:
        self.created_at = created_at
        return self

    def with_expires_at(self, expires_at: int) -> TakeOver:
        self.expires_at = expires_at
        return self

    def with_failed_attempts(self, failed_attempts: int) -> TakeOver:
        self.failed_attempts = failed_attempts
        return self

    def with_revision(self, revision: int) -> TakeOver:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        _type,
        user_identifier,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}:takeOver:{type}:{userIdentifier}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            Type=_type,
            userIdentifier=user_identifier,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):takeOver:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):takeOver:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):takeOver:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get__type_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):takeOver:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('_type')

    @classmethod
    def get_user_identifier_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):takeOver:(?P<type>.+):(?P<userIdentifier>.+)', grn)
        if match is None:
            return None
        return match.group('user_identifier')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[TakeOver]:
        if data is None:
            return None
        return TakeOver()\
            .with_take_over_id(data.get('takeOverId'))\
            .with_user_id(data.get('userId'))\
            .with_type(data.get('type'))\
            .with_user_identifier(data.get('userIdentifier'))\
            .with_password(data.get('password'))\
            .with_revocable(data.get('revocable'))\
            .with_created_at(data.get('createdAt'))\
            .with_expires_at(data.get('expiresAt'))\
            .with_failed_attempts(data.get('failedAttempts'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "takeOverId": self.take_over_id,
            "userId": self.user_id,
            "type": self.type,
            "userIdentifier": self.user_identifier,
            "password": self.password,
            "revocable": self.revocable,
            "createdAt": self.created_at,
            "expiresAt": self.expires_at,
            "failedAttempts": self.failed_attempts,
            "revision": self.revision,
        }


class Account(core.Gs2Model):
    account_id: str = None
    user_id: str = None
    password: str = None
    time_offset: int = None
    ban_statuses: List[BanStatus] = None
    banned: bool = None
    last_authenticated_at: int = None
    deletion_requested_at: int = None
    deletion_scheduled_at: int = None
    created_at: int = None
    revision: int = None

    def with_account_id(self, account_id: str) -> Account:
        self.account_id = account_id
        return self

    def with_user_id(self, user_id: str) -> Account:
        self.user_id = user_id
        return self

    def with_password(self, password: str) -> Account:
        self.password = password
        return self

    def with_time_offset(self, time_offset: int) -> Account:
        self.time_offset = time_offset
        return self

    def with_ban_statuses(self, ban_statuses: List[BanStatus]) -> Account:
        self.ban_statuses = ban_statuses
        return self

    def with_banned(self, banned: bool) -> Account:
        self.banned = banned
        return self

    def with_last_authenticated_at(self, last_authenticated_at: int) -> Account:
        self.last_authenticated_at = last_authenticated_at
        return self

    def with_deletion_requested_at(self, deletion_requested_at: int) -> Account:
        self.deletion_requested_at = deletion_requested_at
        return self

    def with_deletion_scheduled_at(self, deletion_scheduled_at: int) -> Account:
        self.deletion_scheduled_at = deletion_scheduled_at
        return self

    def with_created_at(self, created_at: int) -> Account:
        self.created_at = created_at
        return self

    def with_revision(self, revision: int) -> Account:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        user_id,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}:account:{userId}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            userId=user_id,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get_user_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+):account:(?P<userId>.+)', grn)
        if match is None:
            return None
        return match.group('user_id')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[Account]:
        if data is None:
            return None
        return Account()\
            .with_account_id(data.get('accountId'))\
            .with_user_id(data.get('userId'))\
            .with_password(data.get('password'))\
            .with_time_offset(data.get('timeOffset'))\
            .with_ban_statuses(None if data.get('banStatuses') is None else [
                BanStatus.from_dict(data.get('banStatuses')[i])
                for i in range(len(data.get('banStatuses')))
            ])\
            .with_banned(data.get('banned'))\
            .with_last_authenticated_at(data.get('lastAuthenticatedAt'))\
            .with_deletion_requested_at(data.get('deletionRequestedAt'))\
            .with_deletion_scheduled_at(data.get('deletionScheduledAt'))\
            .with_created_at(data.get('createdAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "accountId": self.account_id,
            "userId": self.user_id,
            "password": self.password,
            "timeOffset": self.time_offset,
            "banStatuses": None if self.ban_statuses is None else [
                self.ban_statuses[i].to_dict() if self.ban_statuses[i] else None
                for i in range(len(self.ban_statuses))
            ],
            "banned": self.banned,
            "lastAuthenticatedAt": self.last_authenticated_at,
            "deletionRequestedAt": self.deletion_requested_at,
            "deletionScheduledAt": self.deletion_scheduled_at,
            "createdAt": self.created_at,
            "revision": self.revision,
        }


class Namespace(core.Gs2Model):
    namespace_id: str = None
    name: str = None
    description: str = None
    transaction_setting: TransactionSetting = None
    transaction_setting_v2: TransactionSettingV2 = None
    change_password_if_take_over: bool = None
    different_user_id_for_login_and_data_retention: bool = None
    create_account_script: ScriptSetting = None
    authentication_script: ScriptSetting = None
    create_take_over_script: ScriptSetting = None
    do_take_over_script: ScriptSetting = None
    ban_script: ScriptSetting = None
    un_ban_script: ScriptSetting = None
    account_deletion_setting: AccountDeletionSetting = None
    request_deletion_script: ScriptSetting = None
    cancel_deletion_script: ScriptSetting = None
    execute_deletion_script: ScriptSetting = None
    revocation_setting: RevocationSetting = None
    log_setting: LogSetting = None
    created_at: int = None
    updated_at: int = None
    revision: int = None

    def with_namespace_id(self, namespace_id: str) -> Namespace:
        self.namespace_id = namespace_id
        return self

    def with_name(self, name: str) -> Namespace:
        self.name = name
        return self

    def with_description(self, description: str) -> Namespace:
        self.description = description
        return self

    def with_transaction_setting(self, transaction_setting: TransactionSetting) -> Namespace:
        self.transaction_setting = transaction_setting
        return self

    def with_transaction_setting_v2(self, transaction_setting_v2: TransactionSettingV2) -> Namespace:
        self.transaction_setting_v2 = transaction_setting_v2
        return self

    def with_change_password_if_take_over(self, change_password_if_take_over: bool) -> Namespace:
        self.change_password_if_take_over = change_password_if_take_over
        return self

    def with_different_user_id_for_login_and_data_retention(self, different_user_id_for_login_and_data_retention: bool) -> Namespace:
        self.different_user_id_for_login_and_data_retention = different_user_id_for_login_and_data_retention
        return self

    def with_create_account_script(self, create_account_script: ScriptSetting) -> Namespace:
        self.create_account_script = create_account_script
        return self

    def with_authentication_script(self, authentication_script: ScriptSetting) -> Namespace:
        self.authentication_script = authentication_script
        return self

    def with_create_take_over_script(self, create_take_over_script: ScriptSetting) -> Namespace:
        self.create_take_over_script = create_take_over_script
        return self

    def with_do_take_over_script(self, do_take_over_script: ScriptSetting) -> Namespace:
        self.do_take_over_script = do_take_over_script
        return self

    def with_ban_script(self, ban_script: ScriptSetting) -> Namespace:
        self.ban_script = ban_script
        return self

    def with_un_ban_script(self, un_ban_script: ScriptSetting) -> Namespace:
        self.un_ban_script = un_ban_script
        return self

    def with_account_deletion_setting(self, account_deletion_setting: AccountDeletionSetting) -> Namespace:
        self.account_deletion_setting = account_deletion_setting
        return self

    def with_request_deletion_script(self, request_deletion_script: ScriptSetting) -> Namespace:
        self.request_deletion_script = request_deletion_script
        return self

    def with_cancel_deletion_script(self, cancel_deletion_script: ScriptSetting) -> Namespace:
        self.cancel_deletion_script = cancel_deletion_script
        return self

    def with_execute_deletion_script(self, execute_deletion_script: ScriptSetting) -> Namespace:
        self.execute_deletion_script = execute_deletion_script
        return self

    def with_revocation_setting(self, revocation_setting: RevocationSetting) -> Namespace:
        self.revocation_setting = revocation_setting
        return self

    def with_log_setting(self, log_setting: LogSetting) -> Namespace:
        self.log_setting = log_setting
        return self

    def with_created_at(self, created_at: int) -> Namespace:
        self.created_at = created_at
        return self

    def with_updated_at(self, updated_at: int) -> Namespace:
        self.updated_at = updated_at
        return self

    def with_revision(self, revision: int) -> Namespace:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
    ):
        return 'grn:gs2:{region}:{ownerId}:account:{namespaceName}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):account:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    def get(self, key, default=None):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return default

    def __getitem__(self, key):
        items = self.to_dict()
        if key in items.keys():
            return items[key]
        return None

    @staticmethod
    def from_dict(
        data: Dict[str, Any],
    ) -> Optional[Namespace]:
        if data is None:
            return None
        return Namespace()\
            .with_namespace_id(data.get('namespaceId'))\
            .with_name(data.get('name'))\
            .with_description(data.get('description'))\
            .with_transaction_setting(TransactionSetting.from_dict(data.get('transactionSetting')))\
            .with_transaction_setting_v2(TransactionSettingV2.from_dict(data.get('transactionSettingV2')))\
            .with_change_password_if_take_over(data.get('changePasswordIfTakeOver'))\
            .with_different_user_id_for_login_and_data_retention(data.get('differentUserIdForLoginAndDataRetention'))\
            .with_create_account_script(ScriptSetting.from_dict(data.get('createAccountScript')))\
            .with_authentication_script(ScriptSetting.from_dict(data.get('authenticationScript')))\
            .with_create_take_over_script(ScriptSetting.from_dict(data.get('createTakeOverScript')))\
            .with_do_take_over_script(ScriptSetting.from_dict(data.get('doTakeOverScript')))\
            .with_ban_script(ScriptSetting.from_dict(data.get('banScript')))\
            .with_un_ban_script(ScriptSetting.from_dict(data.get('unBanScript')))\
            .with_account_deletion_setting(AccountDeletionSetting.from_dict(data.get('accountDeletionSetting')))\
            .with_request_deletion_script(ScriptSetting.from_dict(data.get('requestDeletionScript')))\
            .with_cancel_deletion_script(ScriptSetting.from_dict(data.get('cancelDeletionScript')))\
            .with_execute_deletion_script(ScriptSetting.from_dict(data.get('executeDeletionScript')))\
            .with_revocation_setting(RevocationSetting.from_dict(data.get('revocationSetting')))\
            .with_log_setting(LogSetting.from_dict(data.get('logSetting')))\
            .with_created_at(data.get('createdAt'))\
            .with_updated_at(data.get('updatedAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "namespaceId": self.namespace_id,
            "name": self.name,
            "description": self.description,
            "transactionSetting": self.transaction_setting.to_dict() if self.transaction_setting else None,
            "transactionSettingV2": self.transaction_setting_v2.to_dict() if self.transaction_setting_v2 else None,
            "changePasswordIfTakeOver": self.change_password_if_take_over,
            "differentUserIdForLoginAndDataRetention": self.different_user_id_for_login_and_data_retention,
            "createAccountScript": self.create_account_script.to_dict() if self.create_account_script else None,
            "authenticationScript": self.authentication_script.to_dict() if self.authentication_script else None,
            "createTakeOverScript": self.create_take_over_script.to_dict() if self.create_take_over_script else None,
            "doTakeOverScript": self.do_take_over_script.to_dict() if self.do_take_over_script else None,
            "banScript": self.ban_script.to_dict() if self.ban_script else None,
            "unBanScript": self.un_ban_script.to_dict() if self.un_ban_script else None,
            "accountDeletionSetting": self.account_deletion_setting.to_dict() if self.account_deletion_setting else None,
            "requestDeletionScript": self.request_deletion_script.to_dict() if self.request_deletion_script else None,
            "cancelDeletionScript": self.cancel_deletion_script.to_dict() if self.cancel_deletion_script else None,
            "executeDeletionScript": self.execute_deletion_script.to_dict() if self.execute_deletion_script else None,
            "revocationSetting": self.revocation_setting.to_dict() if self.revocation_setting else None,
            "logSetting": self.log_setting.to_dict() if self.log_setting else None,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
            "revision": self.revision,
        }