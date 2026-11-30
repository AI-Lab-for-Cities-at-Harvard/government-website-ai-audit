# Columns of governments_anonymized.csv (one row per audited government, anonymized)

One row per audited government. Names, identifiers and audit batch are removed, rows are in random order and `id` is an arbitrary label. Level of government is kept; `country` is kept except that the Latin American cities are grouped as "Latin America".

- **blocks_ai_over_60pct**: Yes when more than 60% of the official domains the complete answer depends on refused an AI agent (401/402/403/429, bot challenge or CAPTCHA) during the audit. Connection failures and outages don't count.
- **pct_official_domains_refusing_ai / official_domains_refusing_ai**: the share and count behind that flag.
- **number_of_domains**: distinct web hosts cited as sources in the government's answer key, at every level of government. **number_of_official_domains** counts those that pass the official-domain test.
- **home_site_refused_ai**: the government's main website refused an AI agent or the declared research client.
- **pct_answer_steps_behind_block**: share of answer-key steps whose official source refused agents (or only rendered with JavaScript).
- **pct_answer_steps_site_down**: share of answer-key steps whose official source was down or unreachable (not a refusal).
- **has_cms / cms_product**: content management system detected by the platform probe ("not detected" can mean a custom or unrecognised platform).
- **percentage_gov_only / percentage_web_only**: share of answer-key steps covered, official sites only vs open web; main analysis set (Claude Haiku, Claude Sonnet, GPT-6 Luna, first run, core questions), so every government is measured by the same models. **gap_points** is the difference.
- **critical_pct_***: the same for critical steps only.
- **sonnet_* / gpt6_luna_***: the same per model, where run.
- **life_experience_pct_web / service_question_pct_web**: open-web coverage by question type.
- **pct_web_answers_citing_unofficial**: open-web answers citing at least one unofficial source.
- **issues_***: counts of answer-key observations by criterion: CA6 outdated, CA7 conflicting, CA3 PDF or other non-HTML only, CA8 other language only.
- **gov_only_beats_web**: Yes when official sites alone scored higher than the open web.
- **gov_only_over_50pct**: Yes when official sites alone covered more than 50% of the answer steps.
- **digital_services_team, content_roles, chief_digital_or_data_officer, content_policy**: public evidence from governance/digital_teams.json. "yes" = a page we opened confirmed it; "unclear" = partial or unverifiable evidence; "not_found" = searched, nothing found (not proof of absence).
- Small samples: most governments have 12–24 answers, so per-government percentages are noisy (two identical runs differed by a median of 11 points).
