from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("commandcenter", "0053_bloodhoundconfiguration_allow_project_fallback"),
    ]

    operations = [
        migrations.AddField(
            model_name="reportconfiguration",
            name="require_evidence_captions",
            field=models.BooleanField(
                default=True,
                help_text=(
                    "When enabled, users must provide a caption for every piece of evidence. "
                    "When disabled, captions are optional and evidence without a caption is "
                    "embedded without a figure caption line in generated reports."
                ),
                verbose_name="Require Evidence Captions",
            ),
        ),
    ]
