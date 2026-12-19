# Part of Office Custom Suite. See LICENSE file for full copyright and licensing details.
# Import Python subpackages (models, controllers, wizards) here as you add them.


def _post_init_hook(env):
    """Rename the default company to ARSIAN on fresh installations."""
    company = env.ref('base.main_company', raise_if_not_found=False)
    if company and company.name == 'My Company':
        company.name = 'ARSIAN'
