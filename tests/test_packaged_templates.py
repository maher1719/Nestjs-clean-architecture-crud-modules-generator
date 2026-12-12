from generator.structure.output_mapper import build_output_mapping
from generator.structure.rendering import default_templates_dir, load_template


def test_every_mapped_template_is_packaged():
    mapping = build_output_mapping("Comment", "comments")
    for template_path in mapping:
        assert load_template(default_templates_dir(), template_path)


def test_nested_controller_template_is_packaged():
    assert load_template(
        default_templates_dir(),
        "presentation/controllers/nested-list.controller.ts.tpl",
    )