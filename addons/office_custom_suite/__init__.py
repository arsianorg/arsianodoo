# Part of Office Custom Suite. See LICENSE file for full copyright and licensing details.

from . import models


def _post_init_hook(env):
    """Idempotently initialize ARSIAN company with India, INR, and l10n_in CoA."""
    company = env.ref('base.main_company', raise_if_not_found=False)
    if not company:
        return

    vals = {}
    if company.name == 'My Company':
        vals['name'] = 'ARSIAN'

    india = env.ref('base.in', raise_if_not_found=False)
    inr = env.ref('base.INR', raise_if_not_found=False)
    if india and company.country_id != india:
        vals['country_id'] = india.id
        if inr and company.currency_id != inr:
            vals['currency_id'] = inr.id

    if vals:
        company.write(vals)

    if not company.chart_template:
        env['account.chart.template'].try_loading('in', company=company)
