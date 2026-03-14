# XML-First Muscle Upgrade: Native Tracked Changes Plan

## Objective
Upgrade `tools/xml_editor.py` to support Native Tracked Changes, ensuring that redlines are injected as standard Word `<w:ins>` and `<w:del>` elements so that users can use the "Accept/Reject" interface in Microsoft Word.

## Phase 1: Tool Enhancement
1. **Namespace & ID Management**:
   - Register the XML namespaces required for word processing and standard XML metadata (`xml:space="preserve"`).
   - Implement `get_next_revision_id(root)`: A helper function that scans the XML tree for existing revision nodes (`w:ins`, `w:del`, `w:rPrChange`, `w:pPrChange`) to find the maximum `w:id` and returns the next integer. This prevents ID collisions.

2. **Refactor `inject_redline`**:
   - Replace the simplistic text replacement approach with full node manipulation.
   - For a given `search_text` within a `<w:t>` (text) run, split the run into multiple components (prefix, match, suffix).
   - Create a `<w:del>` node wrapping a new `<w:r>` with `<w:delText>` containing the original `search_text`. Set the `w:id`, `w:author` (e.g., "Lex-Kitch AI"), and `w:date`.
   - Create a `<w:ins>` node wrapping a new `<w:r>` with `<w:t>` containing the `insert_text`.
   - Re-insert these generated nodes back into the parent `<w:p>` paragraph in the exact location of the original run.

## Phase 2: Validation
- **End-to-End Test**:
  - Run the enhanced `tools/xml_editor.py` on the existing `data/test_samples/weak_lease.docx` to redline the indemnification clause.
  - The script will extract the file, parse the XML, locate the target string, replace the target run with properly tagged `<w:del>` and `<w:ins>` nodes, and re-zip the package to `data/test_samples/tracked_lease.docx`.
  - Validate the XML structure manually by running an unzip command to check that the `w:del` and `w:ins` tags are correctly placed and formatted.