# -*- coding: utf-8 -*-

"""
CLB（负载均衡）实例配置
"""

# CLB实例配置列表
clb_configs = [
    {
        'name': 'demo-cn-dev-clb-hs-sh',
        'subnet_id': 'subnet-xxxxxxxx',  # 替换为实际的子网ID
        'type': 'public',
        'load_balancer_spec': 'small_1',
        'description': '',
        'eip': {
            'bandwidth': 50,
            'eip_billing_type': 3 # 按量付费，实际流量
        }
    }
]