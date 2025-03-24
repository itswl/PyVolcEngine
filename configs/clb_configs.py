# -*- coding: utf-8 -*-

"""
CLB（负载均衡）实例配置
"""

# CLB实例配置列表
clb_configs = [
    {
        'name': 'demo-cn-clb',
        'subnet_id': 'subnet-xxxxxxxx',  # 替换为实际的子网ID
        'type': 'public',
        'load_balancer_spec': 'medium_1',
        'description': '',
        'eip': {
            'bandwidth': 100,
            'eip_billing_type': 3 # 按量付费，实际流量
        }
    },    
    {
        'name': 'demo-cn-infra-prod-clb-demo-server',
        'subnet_id': 'subnet-xxxxxxxx',  # 替换为实际的子网ID
        'type': 'public',
        'load_balancer_spec': 'small_2',
        'description': '',
        'eip': {
            'bandwidth': 100,
            'eip_billing_type': 3 # 按量付费，实际流量
        }
    }
]