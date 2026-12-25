import unittest

from benchmark_prompts import agent_prompt


class BenchmarkPromptsTest(unittest.TestCase):
    def test_handoff_has_instructions_but_no_unset_focus(self):
        prompt = agent_prompt("handoff-document.md")
        self.assertIn("## Next Steps", prompt)
        self.assertNotIn("Additional focus:", prompt)
        self.assertNotIn("{%", prompt)
        self.assertNotIn("{{additionalFocus}}", prompt)
