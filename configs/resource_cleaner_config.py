# coding: utf-8

# 需要清理的PostgreSQL实例配置
pg_resources = {
    "instances": [
        {
            "instance_id": "postgres-xxxxxxxx",
            "eip_address": "IP_PLACEHOLDER_1"
        },
        {
            "instance_id": "postgres-yyyyyyyy",
            "eip_address": "IP_PLACEHOLDER_2"
        }
    ]
}

# 需要清理的Redis实例配置
redis_resources = {
    "instances": []
}