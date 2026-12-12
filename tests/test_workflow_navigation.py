"""Tests for the workflow scroll component's Python integration."""

import unittest
from unittest.mock import patch

from frontend.workflow_navigation import keep_workflow_at_top


class WorkflowNavigationTests(unittest.TestCase):
    def test_component_receives_step_with_stable_identity(self) -> None:
        with patch("frontend.workflow_navigation._scroll_on_step_change") as component:
            for step in (1, 2, 3, 4, 2, 1):
                keep_workflow_at_top(step)
            self.assertEqual(
                [call.kwargs for call in component.call_args_list],
                [
                    {"key": "workflow_scroll", "data": {"step": step}, "height": 0}
                    for step in (1, 2, 3, 4, 2, 1)
                ],
            )


if __name__ == "__main__":
    unittest.main()
