from datetime import datetime, timedelta
import random
from ..db import SessionLocal
from ..models.models import (
    Experiment, ExperimentVersion, MetricDefinition, SampleStatistics,
    AnomalyEvent, ReviewComment, FreezeOrder, ReleaseRelation,
    ExperimentStatus, MetricType, MetricDirection, FreezeStatus
)

def generate_seed_data():
    db = SessionLocal()

    if db.query(Experiment).count() > 0:
        db.close()
        return

    teams = ["增长团队", "变现团队", "用户体验团队", "推荐团队", "搜索团队"]
    owners = ["张伟", "李娜", "王芳", "刘洋", "陈明", "赵丽", "孙强", "周敏"]

    experiments_data = [
        {"name": "新推荐算法A/B测试", "description": "基于深度学习的推荐算法优化实验", "tags": "推荐,算法,深度学习"},
        {"name": "首页改版实验", "description": "新版首页布局和内容展示优化", "tags": "首页,UI,改版"},
        {"name": "搜索结果排序优化", "description": "优化搜索结果排序算法提升相关性", "tags": "搜索,排序,相关性"},
        {"name": "Push推送策略调整", "description": "优化Push推送时间和内容提升点击率", "tags": "Push,推送,运营"},
        {"name": "商品详情页优化", "description": "优化商品详情页加载速度和展示效果", "tags": "商品,详情页,性能"},
        {"name": "购物车流程简化", "description": "简化购物流程减少步骤提升转化", "tags": "购物车,转化,流程"},
        {"name": "新用户引导优化", "description": "优化新用户首次使用引导流程", "tags": "新用户,引导,体验"},
        {"name": "评论展示策略调整", "description": "调整评论排序和展示策略", "tags": "评论,社区,排序"},
        {"name": "视频播放体验优化", "description": "优化视频加载和播放体验", "tags": "视频,播放,体验"},
        {"name": "广告位布局调整", "description": "优化广告位位置和展示形式", "tags": "广告,变现,布局"},
        {"name": "会员权益展示优化", "description": "优化会员权益页面和权益说明", "tags": "会员,权益,转化"},
        {"name": "搜索联想词优化", "description": "优化搜索联想词准确性和相关性", "tags": "搜索,联想词,体验"},
    ]

    experiments = []
    base_date = datetime.utcnow() - timedelta(days=60)

    for i, exp_data in enumerate(experiments_data):
        status_choices = [
            ExperimentStatus.COMPLETED,
            ExperimentStatus.COMPLETED,
            ExperimentStatus.RUNNING,
            ExperimentStatus.STOPPED_EARLY,
            ExperimentStatus.FROZEN,
        ]
        status = random.choice(status_choices)

        is_early_stop = status == ExperimentStatus.STOPPED_EARLY

        start_date = base_date + timedelta(days=i*5)
        if status in [ExperimentStatus.COMPLETED, ExperimentStatus.FROZEN]:
            end_date = start_date + timedelta(days=random.randint(14, 30))
        else:
            end_date = None

        experiment = Experiment(
            name=exp_data["name"],
            description=exp_data["description"],
            owner=random.choice(owners),
            team=random.choice(teams),
            tags=exp_data["tags"],
            status=status,
            start_date=start_date,
            end_date=end_date,
            planned_duration_days=14,
            is_early_stop=is_early_stop,
            early_stop_reason="样本量已达到统计显著性" if is_early_stop else None
        )
        db.add(experiment)
        experiments.append(experiment)

    db.commit()

    for experiment in experiments:
        version = ExperimentVersion(
            experiment_id=experiment.id,
            version_number=f"v1.0.{experiment.id}",
            description=f"{experiment.name}的初始版本",
            hypothesis="优化算法可以提升核心指标",
            control_group_ratio=0.5,
            treatment_group_ratio=0.5,
            min_sample_size=random.randint(5000, 20000),
            actual_sample_size=random.randint(3000, 25000),
            observation_days=random.randint(7, 21)
        )
        db.add(version)

    db.commit()

    versions = db.query(ExperimentVersion).all()

    metric_templates = [
        {"name": "点击率", "code": "ctr", "type": MetricType.CORE, "direction": MetricDirection.POSITIVE},
        {"name": "转化率", "code": "cvr", "type": MetricType.CORE, "direction": MetricDirection.POSITIVE},
        {"name": "留存率", "code": "retention", "type": MetricType.CORE, "direction": MetricDirection.POSITIVE},
        {"name": "DAU", "code": "dau", "type": MetricType.CORE, "direction": MetricDirection.POSITIVE},
        {"name": "页面停留时长", "code": "stay_time", "type": MetricType.GUARDRAIL, "direction": MetricDirection.NEUTRAL},
        {"name": "跳出率", "code": "bounce_rate", "type": MetricType.GUARDRAIL, "direction": MetricDirection.NEGATIVE},
        {"name": "崩溃率", "code": "crash_rate", "type": MetricType.GUARDRAIL, "direction": MetricDirection.NEGATIVE},
        {"name": "延迟加载率", "code": "slow_load_rate", "type": MetricType.GUARDRAIL, "direction": MetricDirection.NEGATIVE},
        {"name": "次均时长", "code": "avg_session_time", "type": MetricType.SECONDARY, "direction": MetricDirection.POSITIVE},
        {"name": "人均曝光", "code": "avg_exposure", "type": MetricType.SECONDARY, "direction": MetricDirection.POSITIVE},
    ]

    for version in versions:
        selected_metrics = random.sample(metric_templates, random.randint(3, 6))
        for metric_template in selected_metrics:
            metric = MetricDefinition(
                version_id=version.id,
                experiment_id=version.experiment_id,
                name=metric_template["name"],
                code=metric_template["code"],
                metric_type=metric_template["type"],
                direction=metric_template["direction"],
                formula=f"SUM(event)/COUNT(DISTINCT user_id)" if metric_template["type"] == MetricType.CORE else "AVG(value)",
                aggregation_method="AVG" if "rate" in metric_template["code"] else "SUM",
                description=f"{metric_template['name']}指标定义",
                baseline_value=round(random.uniform(0.01, 0.5), 4),
                expected_change=round(random.uniform(-0.1, 0.3), 4) if metric_template["direction"] == MetricDirection.POSITIVE else round(random.uniform(-0.3, 0.1), 4)
            )
            db.add(metric)

    db.commit()

    metrics = db.query(MetricDefinition).all()

    for metric in metrics:
        if random.random() < 0.2:
            anomaly = AnomalyEvent(
                metric_id=metric.id,
                experiment_id=metric.experiment_id,
                anomaly_type=random.choice(["数据突增", "数据突降", "趋势异常", "周期性异常"]),
                description="检测到指标异常波动",
                severity=random.choice(["low", "medium", "high"]),
                is_resolved=random.choice([True, False]),
                resolution_note="已排查并标记" if random.random() < 0.5 else None
            )
            db.add(anomaly)

    db.commit()

    for version in versions:
        for group in ["control", "treatment"]:
            sample_stats = SampleStatistics(
                version_id=version.id,
                group_name=group,
                sample_size=random.randint(1000, 10000),
                exposure_count=random.randint(5000, 50000),
                conversion_count=random.randint(100, 1000),
                conversion_rate=round(random.uniform(0.01, 0.3), 4),
                mean_value=round(random.uniform(1.0, 10.0), 2),
                std_value=round(random.uniform(0.5, 5.0), 2)
            )
            db.add(sample_stats)

    db.commit()

    experiments = db.query(Experiment).all()
    for experiment in experiments:
        num_comments = random.randint(1, 4)
        for _ in range(num_comments):
            comment = ReviewComment(
                experiment_id=experiment.id,
                reviewer=random.choice(owners),
                role=random.choice(["产品经理", "数据分析师", "研发负责人", "QA"]),
                comment_type=random.choice(["样本量评估", "指标口径", "结论建议", "风险提示"]),
                content=random.choice([
                    "样本量符合预期，可以进行结论分析",
                    "指标口径需要进一步确认",
                    "建议增加观察周期以提高可信度",
                    "存在一定风险，需要持续监控",
                    "实验数据质量良好",
                    "核心指标提升显著",
                    "需要补充护栏指标分析"
                ]),
                is_approved=random.choice([True, False, None])
            )
            db.add(comment)

    db.commit()

    frozen_experiments = db.query(Experiment).filter(Experiment.status == ExperimentStatus.FROZEN).all()
    for experiment in frozen_experiments:
        freeze_order = FreezeOrder(
            experiment_id=experiment.id,
            order_number=f"FO-{datetime.utcnow().strftime('%Y%m%d')}-{experiment.id}",
            status=FreezeStatus.APPROVED,
            credibility_score=round(random.uniform(60, 95), 2),
            credibility_factors='{"sample_rate": 0.85, "consistency": 0.9}',
            sample_achievement_rate=round(random.uniform(0.8, 1.0), 4),
            anomaly_count=random.randint(0, 2),
            metric_conflict_flag=random.choice([True, False]),
            early_stop_discount=0.0,
            freeze_reason="实验达到预期效果，申请冻结结论",
            freeze_note="结论已确认，可以进入发布流程",
            requested_by=random.choice(owners),
            approved_by=random.choice(owners),
            frozen_at=datetime.utcnow() - timedelta(days=random.randint(1, 10))
        )
        db.add(freeze_order)

    db.commit()

    freeze_orders = db.query(FreezeOrder).filter(FreezeOrder.status == FreezeStatus.APPROVED).all()
    for order in freeze_orders:
        if random.random() < 0.5:
            release = ReleaseRelation(
                freeze_order_id=order.id,
                release_version=f"2.{random.randint(10, 20)}.0",
                release_channel=random.choice(["正式环境", "灰度环境", "内测环境"]),
                release_note=f"随版本 2.{random.randint(10, 20)}.0 发布",
                released_by=random.choice(owners)
            )
            db.add(release)

    db.commit()

    pending_experiments = db.query(Experiment).filter(
        Experiment.status.in_([ExperimentStatus.COMPLETED, ExperimentStatus.STOPPED_EARLY])
    ).all()

    for experiment in pending_experiments[:5]:
        freeze_order = FreezeOrder(
            experiment_id=experiment.id,
            order_number=f"FO-{datetime.utcnow().strftime('%Y%m%d')}-{experiment.id + 100}",
            status=FreezeStatus.PENDING,
            credibility_score=round(random.uniform(50, 85), 2),
            credibility_factors='{"sample_rate": 0.75, "consistency": 0.8}',
            sample_achievement_rate=round(random.uniform(0.6, 0.95), 4),
            anomaly_count=random.randint(0, 3),
            metric_conflict_flag=random.choice([True, False]),
            early_stop_discount=0.15 if experiment.is_early_stop else 0.0,
            freeze_reason="申请冻结实验结论",
            requested_by=random.choice(owners)
        )
        db.add(freeze_order)

    db.commit()

    completed_experiments = db.query(Experiment).filter(
        Experiment.status == ExperimentStatus.COMPLETED
    ).all()

    for exp in completed_experiments[:3]:
        exp.status = ExperimentStatus.RELEASED

    db.commit()

    db.close()
    print("Seed data generated successfully!")

if __name__ == "__main__":
    generate_seed_data()
