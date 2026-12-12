"""Browser behavior shared by the guided workflow's steps."""

import streamlit as st


_scroll_on_step_change = st.components.v2.component(
    "workflow_scroll",
    html="<span></span>",
    js="""
const previousSteps = new WeakMap();
export default function ({data, parentElement}) {
  const previousStep = previousSteps.get(parentElement);
  const currentStep = String(data.step);
  previousSteps.set(parentElement, currentStep);
  if (previousStep !== undefined && previousStep !== currentStep) {
    const main = document.getElementById("stMain");
    if (!main) {
      console.error("Workflow navigation could not find the main scroll area.");
      return;
    }
    main.scrollTo({top: 0, behavior: "instant"});
  }
}
""",
)


def keep_workflow_at_top(step: int) -> None:
    """Reset the main scroll position only when the workflow step changes."""
    _scroll_on_step_change(key="workflow_scroll", data={"step": step}, height=0)
