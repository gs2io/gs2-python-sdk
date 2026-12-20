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


class Config(core.Gs2Model):
    key: str = None
    value: str = None

    def with_key(self, key: str) -> Config:
        self.key = key
        return self

    def with_value(self, value: str) -> Config:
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
    ) -> Optional[Config]:
        if data is None:
            return None
        return Config()\
            .with_key(data.get('key'))\
            .with_value(data.get('value'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "key": self.key,
            "value": self.value,
        }


class AcquireAction(core.Gs2Model):
    action: str = None
    request: str = None

    def with_action(self, action: str) -> AcquireAction:
        self.action = action
        return self

    def with_request(self, request: str) -> AcquireAction:
        self.request = request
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
    ) -> Optional[AcquireAction]:
        if data is None:
            return None
        return AcquireAction()\
            .with_action(data.get('action'))\
            .with_request(data.get('request'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "action": self.action,
            "request": self.request,
        }


class CounterReward(core.Gs2Model):
    threshold: int = None
    acquire_actions: List[AcquireAction] = None
    minimum_contribution: int = None

    def with_threshold(self, threshold: int) -> CounterReward:
        self.threshold = threshold
        return self

    def with_acquire_actions(self, acquire_actions: List[AcquireAction]) -> CounterReward:
        self.acquire_actions = acquire_actions
        return self

    def with_minimum_contribution(self, minimum_contribution: int) -> CounterReward:
        self.minimum_contribution = minimum_contribution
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
    ) -> Optional[CounterReward]:
        if data is None:
            return None
        return CounterReward()\
            .with_threshold(data.get('threshold'))\
            .with_acquire_actions(None if data.get('acquireActions') is None else [
                AcquireAction.from_dict(data.get('acquireActions')[i])
                for i in range(len(data.get('acquireActions')))
            ])\
            .with_minimum_contribution(data.get('minimumContribution'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "threshold": self.threshold,
            "acquireActions": None if self.acquire_actions is None else [
                self.acquire_actions[i].to_dict() if self.acquire_actions[i] else None
                for i in range(len(self.acquire_actions))
            ],
            "minimumContribution": self.minimum_contribution,
        }


class CounterModel(core.Gs2Model):
    counter_model_id: str = None
    name: str = None
    metadata: str = None
    per_user_limit: int = None
    schedule_event_id: str = None
    minimum_shard_count: int = None
    rewards: List[CounterReward] = None

    def with_counter_model_id(self, counter_model_id: str) -> CounterModel:
        self.counter_model_id = counter_model_id
        return self

    def with_name(self, name: str) -> CounterModel:
        self.name = name
        return self

    def with_metadata(self, metadata: str) -> CounterModel:
        self.metadata = metadata
        return self

    def with_per_user_limit(self, per_user_limit: int) -> CounterModel:
        self.per_user_limit = per_user_limit
        return self

    def with_schedule_event_id(self, schedule_event_id: str) -> CounterModel:
        self.schedule_event_id = schedule_event_id
        return self

    def with_minimum_shard_count(self, minimum_shard_count: int) -> CounterModel:
        self.minimum_shard_count = minimum_shard_count
        return self

    def with_rewards(self, rewards: List[CounterReward]) -> CounterModel:
        self.rewards = rewards
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        counter_name,
    ):
        return 'grn:gs2:{region}:{ownerId}:globalCounter:{namespaceName}:model:{counterName}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            counterName=counter_name,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):model:(?P<counterName>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):model:(?P<counterName>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):model:(?P<counterName>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get_counter_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):model:(?P<counterName>.+)', grn)
        if match is None:
            return None
        return match.group('counter_name')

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
    ) -> Optional[CounterModel]:
        if data is None:
            return None
        return CounterModel()\
            .with_counter_model_id(data.get('counterModelId'))\
            .with_name(data.get('name'))\
            .with_metadata(data.get('metadata'))\
            .with_per_user_limit(data.get('perUserLimit'))\
            .with_schedule_event_id(data.get('scheduleEventId'))\
            .with_minimum_shard_count(data.get('minimumShardCount'))\
            .with_rewards(None if data.get('rewards') is None else [
                CounterReward.from_dict(data.get('rewards')[i])
                for i in range(len(data.get('rewards')))
            ])

    def to_dict(self) -> Dict[str, Any]:
        return {
            "counterModelId": self.counter_model_id,
            "name": self.name,
            "metadata": self.metadata,
            "perUserLimit": self.per_user_limit,
            "scheduleEventId": self.schedule_event_id,
            "minimumShardCount": self.minimum_shard_count,
            "rewards": None if self.rewards is None else [
                self.rewards[i].to_dict() if self.rewards[i] else None
                for i in range(len(self.rewards))
            ],
        }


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


class CurrentCounterMaster(core.Gs2Model):
    namespace_id: str = None
    settings: str = None

    def with_namespace_id(self, namespace_id: str) -> CurrentCounterMaster:
        self.namespace_id = namespace_id
        return self

    def with_settings(self, settings: str) -> CurrentCounterMaster:
        self.settings = settings
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
    ):
        return 'grn:gs2:{region}:{ownerId}:globalCounter:{namespaceName}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+)', grn)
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
    ) -> Optional[CurrentCounterMaster]:
        if data is None:
            return None
        return CurrentCounterMaster()\
            .with_namespace_id(data.get('namespaceId'))\
            .with_settings(data.get('settings'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "namespaceId": self.namespace_id,
            "settings": self.settings,
        }


class CounterModelMaster(core.Gs2Model):
    counter_model_id: str = None
    name: str = None
    description: str = None
    metadata: str = None
    per_user_limit: int = None
    schedule_event_id: str = None
    minimum_shard_count: int = None
    rewards: List[CounterReward] = None
    created_at: int = None
    updated_at: int = None
    revision: int = None

    def with_counter_model_id(self, counter_model_id: str) -> CounterModelMaster:
        self.counter_model_id = counter_model_id
        return self

    def with_name(self, name: str) -> CounterModelMaster:
        self.name = name
        return self

    def with_description(self, description: str) -> CounterModelMaster:
        self.description = description
        return self

    def with_metadata(self, metadata: str) -> CounterModelMaster:
        self.metadata = metadata
        return self

    def with_per_user_limit(self, per_user_limit: int) -> CounterModelMaster:
        self.per_user_limit = per_user_limit
        return self

    def with_schedule_event_id(self, schedule_event_id: str) -> CounterModelMaster:
        self.schedule_event_id = schedule_event_id
        return self

    def with_minimum_shard_count(self, minimum_shard_count: int) -> CounterModelMaster:
        self.minimum_shard_count = minimum_shard_count
        return self

    def with_rewards(self, rewards: List[CounterReward]) -> CounterModelMaster:
        self.rewards = rewards
        return self

    def with_created_at(self, created_at: int) -> CounterModelMaster:
        self.created_at = created_at
        return self

    def with_updated_at(self, updated_at: int) -> CounterModelMaster:
        self.updated_at = updated_at
        return self

    def with_revision(self, revision: int) -> CounterModelMaster:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        counter_name,
    ):
        return 'grn:gs2:{region}:{ownerId}:globalCounter:{namespaceName}:master:model:{counterName}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            counterName=counter_name,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):master:model:(?P<counterName>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):master:model:(?P<counterName>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):master:model:(?P<counterName>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get_counter_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):master:model:(?P<counterName>.+)', grn)
        if match is None:
            return None
        return match.group('counter_name')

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
    ) -> Optional[CounterModelMaster]:
        if data is None:
            return None
        return CounterModelMaster()\
            .with_counter_model_id(data.get('counterModelId'))\
            .with_name(data.get('name'))\
            .with_description(data.get('description'))\
            .with_metadata(data.get('metadata'))\
            .with_per_user_limit(data.get('perUserLimit'))\
            .with_schedule_event_id(data.get('scheduleEventId'))\
            .with_minimum_shard_count(data.get('minimumShardCount'))\
            .with_rewards(None if data.get('rewards') is None else [
                CounterReward.from_dict(data.get('rewards')[i])
                for i in range(len(data.get('rewards')))
            ])\
            .with_created_at(data.get('createdAt'))\
            .with_updated_at(data.get('updatedAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "counterModelId": self.counter_model_id,
            "name": self.name,
            "description": self.description,
            "metadata": self.metadata,
            "perUserLimit": self.per_user_limit,
            "scheduleEventId": self.schedule_event_id,
            "minimumShardCount": self.minimum_shard_count,
            "rewards": None if self.rewards is None else [
                self.rewards[i].to_dict() if self.rewards[i] else None
                for i in range(len(self.rewards))
            ],
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
            "revision": self.revision,
        }


class ReceivedReward(core.Gs2Model):
    received_reward_id: str = None
    counter_name: str = None
    user_id: str = None
    target_id: str = None
    season: int = None
    received_thresholds: List[int] = None
    created_at: int = None
    updated_at: int = None
    revision: int = None

    def with_received_reward_id(self, received_reward_id: str) -> ReceivedReward:
        self.received_reward_id = received_reward_id
        return self

    def with_counter_name(self, counter_name: str) -> ReceivedReward:
        self.counter_name = counter_name
        return self

    def with_user_id(self, user_id: str) -> ReceivedReward:
        self.user_id = user_id
        return self

    def with_target_id(self, target_id: str) -> ReceivedReward:
        self.target_id = target_id
        return self

    def with_season(self, season: int) -> ReceivedReward:
        self.season = season
        return self

    def with_received_thresholds(self, received_thresholds: List[int]) -> ReceivedReward:
        self.received_thresholds = received_thresholds
        return self

    def with_created_at(self, created_at: int) -> ReceivedReward:
        self.created_at = created_at
        return self

    def with_updated_at(self, updated_at: int) -> ReceivedReward:
        self.updated_at = updated_at
        return self

    def with_revision(self, revision: int) -> ReceivedReward:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        user_id,
        counter_name,
        target_id,
        season,
    ):
        return 'grn:gs2:{region}:{ownerId}:globalCounter:{namespaceName}:user:{userId}:reward:received:{counterName}:{targetId}:{season}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            userId=user_id,
            counterName=counter_name,
            targetId=target_id,
            season=season,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):reward:received:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):reward:received:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):reward:received:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get_user_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):reward:received:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('user_id')

    @classmethod
    def get_counter_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):reward:received:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('counter_name')

    @classmethod
    def get_target_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):reward:received:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('target_id')

    @classmethod
    def get_season_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):reward:received:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('season')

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
    ) -> Optional[ReceivedReward]:
        if data is None:
            return None
        return ReceivedReward()\
            .with_received_reward_id(data.get('receivedRewardId'))\
            .with_counter_name(data.get('counterName'))\
            .with_user_id(data.get('userId'))\
            .with_target_id(data.get('targetId'))\
            .with_season(data.get('season'))\
            .with_received_thresholds(None if data.get('receivedThresholds') is None else [
                data.get('receivedThresholds')[i]
                for i in range(len(data.get('receivedThresholds')))
            ])\
            .with_created_at(data.get('createdAt'))\
            .with_updated_at(data.get('updatedAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "receivedRewardId": self.received_reward_id,
            "counterName": self.counter_name,
            "userId": self.user_id,
            "targetId": self.target_id,
            "season": self.season,
            "receivedThresholds": None if self.received_thresholds is None else [
                self.received_thresholds[i]
                for i in range(len(self.received_thresholds))
            ],
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
            "revision": self.revision,
        }


class Contribution(core.Gs2Model):
    contribution_id: str = None
    counter_name: str = None
    user_id: str = None
    target_id: str = None
    season: int = None
    value: int = None
    created_at: int = None
    updated_at: int = None
    revision: int = None

    def with_contribution_id(self, contribution_id: str) -> Contribution:
        self.contribution_id = contribution_id
        return self

    def with_counter_name(self, counter_name: str) -> Contribution:
        self.counter_name = counter_name
        return self

    def with_user_id(self, user_id: str) -> Contribution:
        self.user_id = user_id
        return self

    def with_target_id(self, target_id: str) -> Contribution:
        self.target_id = target_id
        return self

    def with_season(self, season: int) -> Contribution:
        self.season = season
        return self

    def with_value(self, value: int) -> Contribution:
        self.value = value
        return self

    def with_created_at(self, created_at: int) -> Contribution:
        self.created_at = created_at
        return self

    def with_updated_at(self, updated_at: int) -> Contribution:
        self.updated_at = updated_at
        return self

    def with_revision(self, revision: int) -> Contribution:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        user_id,
        counter_name,
        target_id,
        season,
    ):
        return 'grn:gs2:{region}:{ownerId}:globalCounter:{namespaceName}:user:{userId}:contribution:{counterName}:{targetId}:{season}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            userId=user_id,
            counterName=counter_name,
            targetId=target_id,
            season=season,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):contribution:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):contribution:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):contribution:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get_user_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):contribution:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('user_id')

    @classmethod
    def get_counter_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):contribution:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('counter_name')

    @classmethod
    def get_target_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):contribution:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('target_id')

    @classmethod
    def get_season_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):user:(?P<userId>.+):contribution:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('season')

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
    ) -> Optional[Contribution]:
        if data is None:
            return None
        return Contribution()\
            .with_contribution_id(data.get('contributionId'))\
            .with_counter_name(data.get('counterName'))\
            .with_user_id(data.get('userId'))\
            .with_target_id(data.get('targetId'))\
            .with_season(data.get('season'))\
            .with_value(data.get('value'))\
            .with_created_at(data.get('createdAt'))\
            .with_updated_at(data.get('updatedAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "contributionId": self.contribution_id,
            "counterName": self.counter_name,
            "userId": self.user_id,
            "targetId": self.target_id,
            "season": self.season,
            "value": self.value,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
            "revision": self.revision,
        }


class Counter(core.Gs2Model):
    counter_id: str = None
    counter_name: str = None
    target_id: str = None
    season: int = None
    value: int = None
    created_at: int = None
    updated_at: int = None
    revision: int = None

    def with_counter_id(self, counter_id: str) -> Counter:
        self.counter_id = counter_id
        return self

    def with_counter_name(self, counter_name: str) -> Counter:
        self.counter_name = counter_name
        return self

    def with_target_id(self, target_id: str) -> Counter:
        self.target_id = target_id
        return self

    def with_season(self, season: int) -> Counter:
        self.season = season
        return self

    def with_value(self, value: int) -> Counter:
        self.value = value
        return self

    def with_created_at(self, created_at: int) -> Counter:
        self.created_at = created_at
        return self

    def with_updated_at(self, updated_at: int) -> Counter:
        self.updated_at = updated_at
        return self

    def with_revision(self, revision: int) -> Counter:
        self.revision = revision
        return self

    @classmethod
    def create_grn(
        cls,
        region,
        owner_id,
        namespace_name,
        counter_name,
        target_id,
        season,
    ):
        return 'grn:gs2:{region}:{ownerId}:globalCounter:{namespaceName}:counter:{counterName}:{targetId}:{season}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
            counterName=counter_name,
            targetId=target_id,
            season=season,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):counter:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):counter:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):counter:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('namespace_name')

    @classmethod
    def get_counter_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):counter:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('counter_name')

    @classmethod
    def get_target_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):counter:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('target_id')

    @classmethod
    def get_season_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+):counter:(?P<counterName>.+):(?P<targetId>.+):(?P<season>.+)', grn)
        if match is None:
            return None
        return match.group('season')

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
    ) -> Optional[Counter]:
        if data is None:
            return None
        return Counter()\
            .with_counter_id(data.get('counterId'))\
            .with_counter_name(data.get('counterName'))\
            .with_target_id(data.get('targetId'))\
            .with_season(data.get('season'))\
            .with_value(data.get('value'))\
            .with_created_at(data.get('createdAt'))\
            .with_updated_at(data.get('updatedAt'))\
            .with_revision(data.get('revision'))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "counterId": self.counter_id,
            "counterName": self.counter_name,
            "targetId": self.target_id,
            "season": self.season,
            "value": self.value,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
            "revision": self.revision,
        }


class Namespace(core.Gs2Model):
    namespace_id: str = None
    name: str = None
    description: str = None
    transaction_setting: TransactionSetting = None
    transaction_setting_v2: TransactionSettingV2 = None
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
        return 'grn:gs2:{region}:{ownerId}:globalCounter:{namespaceName}'.format(
            region=region,
            ownerId=owner_id,
            namespaceName=namespace_name,
        )

    @classmethod
    def get_region_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('region')

    @classmethod
    def get_owner_id_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+)', grn)
        if match is None:
            return None
        return match.group('owner_id')

    @classmethod
    def get_namespace_name_from_grn(
        cls,
        grn: str,
    ) -> Optional[str]:
        match = re.search('grn:gs2:(?P<region>.+):(?P<ownerId>.+):globalCounter:(?P<namespaceName>.+)', grn)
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
            "logSetting": self.log_setting.to_dict() if self.log_setting else None,
            "createdAt": self.created_at,
            "updatedAt": self.updated_at,
            "revision": self.revision,
        }