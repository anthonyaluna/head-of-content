"""Validate the Coastline video design spec and HyperFrames templates.

Checks are deterministic and offline: token format, WCAG contrast claims,
safe-zone geometry, template wiring, motion assertions, and public-repo hygiene.
"""
import json
import re
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIDEO = ROOT / 'video'
SPEC = json.loads((VIDEO / 'brand/design.json').read_text(encoding='utf-8'))
HEX = re.compile(r'^#[0-9A-F]{6}$')
VALID_MOTION_KINDS = {'appearsBy', 'before', 'staysInFrame', 'keepsMoving'}


def _lin(channel):
    c = channel / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_color):
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _is_cache_path(path: Path) -> bool:
    parts = set(path.parts)
    return '.hyperframes' in parts or 'node_modules' in parts


C = {k: v['hex'] for k, v in SPEC['brand_colors'].items()}
WHITE = '#FFFFFF'
PAIRS = {
    'whitesmoke_on_charcoal': (C['white'], C['charcoal']),
    'yellow_on_charcoal': (C['yellow'], C['charcoal']),
    'charcoal_on_yellow': (C['charcoal'], C['yellow']),
    'whitesmoke_on_sapphire': (C['white'], C['sapphire']),
    'charcoal_on_whitesmoke': (C['charcoal'], C['white']),
    'sapphire_on_whitesmoke': (C['sapphire'], C['white']),
    'gray_on_charcoal_LARGE_ONLY': (C['gray'], C['charcoal']),
    'gray_on_whitesmoke_LARGE_ONLY': (C['gray'], C['white']),
    'yellow_on_sapphire_LARGE_ONLY': (C['yellow'], C['sapphire']),
    'white_on_red_LARGE_ONLY': (WHITE, C['red']),
    'sapphire_on_charcoal_FAIL': (C['sapphire'], C['charcoal']),
    'red_on_charcoal_FAIL': (C['red'], C['charcoal']),
    'yellow_text_on_whitesmoke_FAIL': (C['yellow'], C['white']),
}

# CE Brand Guidelines V3 (2025), pages 32-33.
GUIDE_PRIMARY = {'charcoal': '#333333', 'gray': '#8A8A8A', 'white': '#F5F5F5'}
GUIDE_SECONDARY = {'sapphire': '#126180', 'yellow': '#F6B51F', 'red': '#ED2939'}
RETIRED = ('#00597C', '#003A5E', '#63B8D2', '#FECF52', '#DE2828')


class DesignSpecTests(unittest.TestCase):
    def test_core_theme_keys_present(self):
        for key in ('background', 'text', 'accent', 'accent_2', 'font_title', 'font_body',
                    'font_mono', 'caption_size', 'caption_position', 'max_hold'):
            self.assertIn(key, SPEC)

    def test_all_brand_hex_values_are_uppercase_six_digit(self):
        for name, color in C.items():
            self.assertRegex(color, HEX, name)
        pme = SPEC['sub_brands']['pme']
        for color in [pme['accent'], pme['accent_2'], *pme['rule'], *pme['background_gradient']]:
            self.assertRegex(color, HEX)

    def test_palette_matches_brand_guide_v3(self):
        self.assertEqual(SPEC['background'], GUIDE_PRIMARY['charcoal'])
        self.assertEqual(C, {**GUIDE_PRIMARY, **GUIDE_SECONDARY})
        self.assertEqual(SPEC['modes']['warning_only'], GUIDE_SECONDARY['red'])
        pme = SPEC['sub_brands']['pme']
        self.assertEqual(pme['rule'], list(GUIDE_SECONDARY.values()))

    def test_retired_2012_colors_are_gone_from_templates(self):
        for path in (VIDEO / 'templates').rglob('*.html'):
            if _is_cache_path(path):
                continue
            html = path.read_text(encoding='utf-8').upper()
            for hex_color in RETIRED:
                self.assertNotIn(hex_color, html, path)

    def test_recorded_contrast_ratios_match_computed(self):
        recorded = SPEC['contrast_wcag']
        self.assertEqual(set(recorded), set(PAIRS))
        for name, (fg, bg) in PAIRS.items():
            self.assertAlmostEqual(recorded[name], round(contrast(fg, bg), 1), delta=0.1, msg=name)

    def test_contrast_labels_are_honest(self):
        for name, (fg, bg) in PAIRS.items():
            ratio = contrast(fg, bg)
            if name.endswith('_FAIL'):
                self.assertLess(ratio, 3.0, name)
            elif name.endswith('_LARGE_ONLY'):
                self.assertGreaterEqual(ratio, 3.0, name)
                self.assertLess(ratio, 4.5, name)
            else:
                self.assertGreaterEqual(ratio, 4.5, name)

    def test_caption_chip_and_text_pairs_pass_aa(self):
        dark = SPEC['modes']['dark']
        self.assertGreaterEqual(contrast(dark['chip_text'], dark['chip_bg']), 4.5)
        for bg in dark['background_gradient']:
            self.assertGreaterEqual(contrast(dark['text'], bg), 4.5)
            self.assertGreaterEqual(contrast(dark['accent'], bg), 4.5)
        pme = SPEC['sub_brands']['pme']
        self.assertGreaterEqual(contrast(pme['chip_text'], pme['chip_bg']), 4.5)

    def test_safe_zone_geometry(self):
        z = SPEC['safe_zones']['reels_9x16_1080x1920']
        self.assertEqual((z['top'], z['bottom'], z['left'], z['right']), (288, 1248, 120, 888))
        self.assertLessEqual(SPEC['safe_zones']['captions_bottom_edge_max_y'], z['bottom'])
        self.assertGreaterEqual(SPEC['type_scale_px_1080w']['minimum'], 28)

    def test_v15_safe_zones_overlay_bands_and_formats(self):
        self.assertEqual(SPEC['_meta']['version'], '1.5.0')
        uni = SPEC['safe_zones']['universal_9x16_1080x1920']
        self.assertEqual(uni['upper'], {'top': 288, 'bottom': 840, 'left': 120, 'right': 888})
        self.assertEqual(uni['lower'], {'top': 840, 'bottom': 1248, 'left': 120, 'right': 780})
        land = SPEC['safe_zones']['landscape_16x9_1920x1080']['title_safe_80pct']
        self.assertEqual(land, {'top': 108, 'bottom': 972, 'left': 192, 'right': 1728})
        for fmt in ('reel', 'tiktok', 'youtube_shorts', 'youtube_longform',
                    'youtube_thumbnail', 'overlay', 'overlay_vertical', 'linkedin_card'):
            self.assertIn(fmt, SPEC['formats'], fmt)
        self.assertEqual(SPEC['formats']['reel']['duration_s'], [10, 75])
        ov_bands = SPEC['formats']['overlay_vertical']['collision_free_bands']
        self.assertEqual(ov_bands['stat_card_y'], [288, 406])
        self.assertEqual(ov_bands['lower_third_y'], [1040, 1150])
        self.assertEqual(ov_bands['captions_y'], [1165, 1244])

    def test_ass_style_matches_mobile_caption_spec(self):
        overlay = SPEC['formats']['overlay_vertical']
        ass = overlay['ass']
        self.assertEqual(ass['size_range_px'], [62, 66])
        self.assertEqual(ass['size_px'], 64)
        self.assertEqual(SPEC['caption_size'], ass['size_px'])
        self.assertEqual(SPEC['type_scale_px_1080w']['caption'], ass['size_px'])
        self.assertEqual(ass['max_words_per_cue'], 3)
        self.assertEqual((ass['margin_l'], ass['margin_r'], ass['alignment']), (150, 150, 2))
        center = (overlay['width'] + ass['margin_l'] - ass['margin_r']) / 2
        self.assertEqual(center, ass['center_x'])
        self.assertEqual(center, 540)
        rail = SPEC['safe_zones'][overlay['safe_zone']]['lower']['right']
        self.assertEqual(center + ass['max_ink_width_px'] / 2, rail)
        self.assertEqual(overlay['height'] - ass['margin_v'], overlay['collision_free_bands']['captions_y'][1])
        workflow = (VIDEO / 'desktop-hybrid-workflow.md').read_text(encoding='utf-8')
        fields, values = re.search(r'Format: (Name, Fontname, .*)\nStyle: (Speech,.*)', workflow).groups()
        style = dict(zip(fields.split(', '), values.split(','), strict=True))
        self.assertEqual(style['Fontname'], ass['font'])
        for field, key in [('Fontsize', 'size_px'), ('Alignment', 'alignment'),
                           ('MarginL', 'margin_l'), ('MarginR', 'margin_r'), ('MarginV', 'margin_v')]:
            self.assertEqual(int(style[field]), ass[key])
        self.assertAlmostEqual(float(style['Spacing']), ass['size_px'] * SPEC['type_rules']['caption_tracking_em'])

    def test_never_list_keeps_core_guardrails(self):
        text = ' '.join(SPEC['never']).lower()
        for phrase in ('invent', 'illustrative', 'street addresses', 'disclaimer', 'em dash', 'move out', 'license'):
            self.assertIn(phrase, text)


class TemplateTests(unittest.TestCase):
    TEMPLATES = {
        'reel-data': ['hook', 'stat', 'breakdown', 'captions', 'endcard'],
        'overlay-lower-third': ['lower-third', 'stat-card'],
        'overlay-vertical': ['lower-third', 'stat-card'],
        'youtube-longform': ['chapter', 'callout', 'endscreen'],
    }

    def test_templates_mount_every_scene_and_register_timelines(self):
        for name, scenes in self.TEMPLATES.items():
            base = VIDEO / 'templates' / name
            index = (base / 'index.html').read_text(encoding='utf-8')
            self.assertIn('data-composition-variables', index)
            self.assertIn('window.__episode', index)
            for scene in scenes:
                path = base / 'compositions' / f'{scene}.html'
                self.assertTrue(path.exists(), path)
                self.assertIn(f'data-composition-src="compositions/{scene}.html"', index)
                html = path.read_text(encoding='utf-8')
                self.assertIn('<template', html)
                self.assertIn(f'window.__timelines["{scene}"]', html)
                self.assertNotIn('.play()', html)
                self.assertNotIn('Math.random', html)
                self.assertNotIn('Date.now', html)

    def test_templates_pin_hyperframes_0_10_15_and_valid_motion_assertions(self):
        for name in self.TEMPLATES:
            base = VIDEO / 'templates' / name
            pkg = json.loads((base / 'package.json').read_text(encoding='utf-8'))
            scripts_text = ' '.join(pkg.get('scripts', {}).values())
            self.assertIn('hyperframes@0.10.15', scripts_text, name)
            self.assertNotIn('hyperframes@0.10.11', scripts_text, name)
            motion_path = base / 'index.motion.json'
            self.assertTrue(motion_path.exists(), motion_path)
            motion = json.loads(motion_path.read_text(encoding='utf-8'))
            self.assertEqual(motion.get('version'), 1, motion_path)
            assertions = motion.get('assertions', [])
            self.assertTrue(assertions, motion_path)
            for item in assertions:
                self.assertIn(item.get('kind'), VALID_MOTION_KINDS, item)

    def test_pinned_lint_and_strict_safe_zone_matrix(self):
        cli = 'npx --yes hyperframes@0.10.15'
        for name in self.TEMPLATES:
            package = VIDEO / 'templates' / name / 'package.json'
            scripts = json.loads(package.read_text(encoding='utf-8'))['scripts']
            self.assertEqual(scripts['lint'], f'{cli} lint', name)
            zones = ('reels', 'tiktok', 'shorts') if name in ('reel-data', 'overlay-vertical') else ('standard',)
            for zone in zones:
                key = f'check:{zone}' if zone in ('reels', 'shorts') else 'check'
                self.assertEqual(scripts[key], f'{cli} check --safe-zone {zone} --strict', name)

    def test_brand_scoped_display_type_and_body_fonts(self):
        rules = SPEC['type_rules']
        pme = SPEC['sub_brands']['pme']
        self.assertEqual((SPEC['font_title'], SPEC['font_body']), ('Montserrat', 'Montserrat'))
        self.assertEqual((rules['title_weight'], rules['title_tracking_em']), (900, -0.02))
        self.assertEqual((pme['font_title'], pme['title_weight'], pme['font_body']), ('Oswald', 700, 'Montserrat'))
        for name in self.TEMPLATES:
            base = VIDEO / 'templates' / name
            index = (base / 'index.html').read_text(encoding='utf-8')
            root = re.search(r':root\s*\{([^}]+)\}', index)[1]
            override = re.search(r'html\[data-brand="pme"\]\s*\{([^}]+)\}', index)[1]
            self.assertIn('--font-title: "Montserrat", sans-serif;', root, name)
            self.assertIn('--font-body: "Montserrat", sans-serif;', root, name)
            self.assertIn('--title-weight: 900;', root, name)
            self.assertIn('--title-tracking: -0.02em;', root, name)
            self.assertIn('--font-title: "Oswald", sans-serif;', override, name)
            self.assertIn('--title-weight: 700;', override, name)
            self.assertNotIn('--font-body:', override, name)
            self.assertNotIn('Oswald', index.replace(override, ''), name)
            if name.startswith('overlay-'):
                html = (base / 'compositions/lower-third.html').read_text(encoding='utf-8')
                title = re.search(r'\.lt-name\s*\{([^}]+)\}', html)[1]
            else:
                title = re.search(r'\.title\s*\{([^}]+)\}', index)[1]
            for rule in ('font-family: var(--font-title)', 'font-weight: var(--title-weight)',
                         'text-transform: uppercase', 'letter-spacing: var(--title-tracking)'):
                self.assertIn(rule, title, name)

    def test_vertical_overlay_beats_and_local_animation_times(self):
        base = VIDEO / 'templates/overlay-vertical'
        index = (base / 'index.html').read_text(encoding='utf-8')
        overlay = SPEC['formats']['overlay_vertical']
        motion = json.loads((base / 'index.motion.json').read_text(encoding='utf-8'))
        self.assertEqual(overlay['duration_s'], 7.5)
        self.assertEqual(motion['duration'], overlay['duration_s'])
        self.assertEqual(overlay['beats_s'], {'lower_third': [0, 3.2], 'stat_card': [3.4, 7.5]})
        beats = {'main': [0, overlay['duration_s']], **overlay['beats_s']}
        for key, (start, end) in beats.items():
            scene = key.replace('_', '-')
            tag = re.search(rf'<div [^>]*data-composition-id="{scene}"[^>]*>', index)[0]
            actual = Decimal(re.search(r'data-start="([0-9.]+)"', tag)[1])
            duration = Decimal(re.search(r'data-duration="([0-9.]+)"', tag)[1])
            self.assertEqual((actual, actual + duration), (Decimal(str(start)), Decimal(str(end))), scene)
            if scene == 'main':
                continue
            html = (base / f'compositions/{scene}.html').read_text(encoding='utf-8')
            tweens = re.findall(r'duration: ([0-9.]+)[^}]*\},\s*([0-9.]+)\s*\);', html)
            self.assertTrue(tweens, scene)
            self.assertEqual(Decimal(tweens[0][1]), 0, scene)
            last = max(Decimal(at) + Decimal(length) for length, at in tweens)
            self.assertLessEqual(last, duration, scene)
            self.assertGreaterEqual(last, duration - Decimal('0.04'), scene)

    def test_reel_caption_chips_follow_the_left_grid(self):
        base = VIDEO / 'templates/reel-data'
        index = (base / 'index.html').read_text(encoding='utf-8')
        cap = re.search(r'\.cap\s*\{([^}]+)\}', index)[1]
        band = (base / 'compositions/captions.html').read_text(encoding='utf-8')
        chip = SPEC['formats']['reel']['caption_chip']
        self.assertEqual(chip, {'left': 120, 'max_width': 660, 'align': 'left', 'size_px': 44})
        self.assertRegex(band, r'class="cap-band"[^>]*left: 120px; width: 660px;')
        for rule in ('left: 0;', 'max-width: 100%;', 'text-align: left;', 'font-family: var(--font-body);',
                     'font-size: 44px;', 'font-weight: 800;', 'letter-spacing: -0.02em;'):
            self.assertIn(rule, cap)

    def test_episode_examples_declare_known_variables(self):
        for name in self.TEMPLATES:
            base = VIDEO / 'templates' / name
            index = (base / 'index.html').read_text(encoding='utf-8')
            declared_json = re.search(r"data-composition-variables='(.*?)'", index, re.S).group(1)
            declared = {v['id'] for v in json.loads(declared_json)}
            for episode in (base / 'episodes').glob('*.json'):
                values = json.loads(episode.read_text(encoding='utf-8'))
                self.assertTrue(set(values) <= declared, f'{episode}: {set(values) - declared}')

    def test_example_data_is_marked_illustrative(self):
        for template_name in ('reel-data', 'overlay-vertical', 'youtube-longform'):
            for episode in (VIDEO / 'templates' / template_name / 'episodes').glob('*.json'):
                values = json.loads(episode.read_text(encoding='utf-8'))
                if not values.get('data_source'):
                    self.assertTrue(values.get('illustrative', True), episode)

    def test_v13_static_safe_zone_css_geometry(self):
        # 9:16 lower band must fit x: 120..780 (width <= 660px) to clear TikTok right rail
        cap_html = (VIDEO / 'templates/reel-data/compositions/captions.html').read_text(encoding='utf-8')
        self.assertIn('left: 120px', cap_html)
        self.assertIn('width: 660px', cap_html)
        bd_html = (VIDEO / 'templates/reel-data/compositions/breakdown.html').read_text(encoding='utf-8')
        self.assertIn('width: 660px', bd_html)
        # 16:9 overlays and long-form must respect 80% title-safe margins (192px H / 108px V)
        lt_html = (VIDEO / 'templates/overlay-lower-third/compositions/lower-third.html').read_text(encoding='utf-8')
        self.assertIn('left: 192px', lt_html)
        self.assertIn('bottom: 108px', lt_html)
        sc_html = (VIDEO / 'templates/overlay-lower-third/compositions/stat-card.html').read_text(encoding='utf-8')
        self.assertIn('right: 192px', sc_html)
        self.assertIn('top: 108px', sc_html)
        yt_html = (VIDEO / 'templates/youtube-longform/index.html').read_text(encoding='utf-8')
        self.assertIn('left: 192px', yt_html)
        self.assertIn('top: 108px', yt_html)

    def test_v15_overlay_vertical_collision_free_and_media_extensions(self):
        ov_sc = (VIDEO / 'templates/overlay-vertical/compositions/stat-card.html').read_text(encoding='utf-8')
        self.assertIn('top: 288px', ov_sc)
        self.assertIn('max-height: 118px', ov_sc)
        self.assertIn('text-overflow: ellipsis', ov_sc)
        self.assertIn('justify-content: space-between', ov_sc)
        self.assertNotIn('x: -', ov_sc)
        ov_lt = (VIDEO / 'templates/overlay-vertical/compositions/lower-third.html').read_text(encoding='utf-8')
        self.assertIn('top: 1040px', ov_lt)
        self.assertIn('height: 110px', ov_lt)
        for tname in ('reel-data', 'youtube-longform'):
            idx = (VIDEO / f'templates/{tname}/index.html').read_text(encoding='utf-8')
            for ext_var in ('bg_image', 'book_cover'):
                self.assertIn(f'"id":"{ext_var}"', idx, (tname, ext_var))
            self.assertNotIn('createElement("audio")', idx, tname)
            self.assertNotIn('data-var-src="audio_src"', idx, tname)
        for tname in self.TEMPLATES:
            idx = (VIDEO / f'templates/{tname}/index.html').read_text(encoding='utf-8')
            self.assertIn('{"value":"coastline"', idx, tname)
            self.assertIn('{"value":"pme"', idx, tname)
        cov = (VIDEO / 'brand/platform-coverage.md').read_text(encoding='utf-8')
        self.assertEqual(cov.count('## 1. '), 1)

    def test_copy_rules_and_pme_brand_purity(self):
        for html in (VIDEO / 'templates').rglob('*.html'):
            if not _is_cache_path(html):
                self.assertNotRegex(html.read_text(encoding='utf-8'), r'(?i)\u2014|\bmove[-\u2010\u2011]out\b', html)
        for ep in (VIDEO / 'templates').glob('*/episodes/*.json'):
            values = json.loads(ep.read_text(encoding='utf-8'))
            for k, v in values.items():
                if isinstance(v, str):
                    self.assertNotRegex(v, r'(?i)\u2014|\bmove[-\u2010\u2011]out\b', f'{ep} key={k}')
            if values.get('brand') == 'pme':
                for key in ('logo', 'book_cover', 'bg_image'):
                    self.assertNotIn('coastline_logo', values.get(key, '').lower(), ep)


class PublicRepoHygieneTests(unittest.TestCase):
    def test_no_binary_brand_assets_or_renders_tracked_in_video(self):
        ignore = (VIDEO / '.gitignore').read_text(encoding='utf-8')
        for pattern in ('templates/*/assets/*', '*.mp4', '*.mov', '*.webm', 'renders/'):
            self.assertIn(pattern, ignore)

    def test_no_street_addresses_or_local_paths_in_video_text_files(self):
        address = re.compile(r'\b\d{2,5}\s+[A-Z][a-z]+\s+(St|Street|Ave|Avenue|Blvd|Boulevard|Dr|Drive|Rd|Road|Way|Ln|Lane)\b')
        local_path = re.compile(r'[A-Za-z]:\\Users\\|/Users/[A-Za-z0-9._-]+/|\\\\[A-Za-z0-9._-]+\\')
        for path in VIDEO.rglob('*'):
            if _is_cache_path(path):
                continue
            if path.suffix in {'.md', '.html', '.json'}:
                text = path.read_text(encoding='utf-8')
                self.assertIsNone(address.search(text), path)
                self.assertIsNone(local_path.search(text), path)


if __name__ == '__main__':
    unittest.main()
