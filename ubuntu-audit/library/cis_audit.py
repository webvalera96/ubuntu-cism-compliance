#!/usr/bin/python
# -*- coding: utf-8 -*-

from ansible.module_utils.basic import AnsibleModule
from ansible.module_utils.audit_common import DEFAULT_TIMEOUT, run_batch


def main():
    module = AnsibleModule(
        argument_spec=dict(
            checks=dict(type="list", elements="dict", required=True),
            table_id=dict(type="str", required=True),
            timeout=dict(type="int", default=DEFAULT_TIMEOUT),
        ),
        supports_check_mode=False,
    )

    params = module.params
    timeout = params["timeout"]
    if timeout <= 0:
        module.fail_json(msg="timeout must be a positive number of seconds")

    try:
        results = run_batch(params["checks"], timeout=timeout, table_id=params["table_id"])
    except ValueError as exc:
        module.fail_json(msg=str(exc))

    module.exit_json(changed=False, results=results)


if __name__ == "__main__":
    main()
