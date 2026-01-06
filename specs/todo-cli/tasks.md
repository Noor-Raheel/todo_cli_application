---
description: "Task list for Todo CLI application implementation"
---

# Tasks: Todo In-Memory Python Console Application (Phase I)

**Input**: Design documents from `/specs/1-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure with src/todo_cli/ and tests/ directories
- [X] T002 [P] Initialize Python project with pyproject.toml and basic configuration
- [X] T003 [P] Create basic directory structure in src/todo_cli/ with __init__.py files

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task class in src/todo_cli/task.py with ID, description, status, timestamp
- [X] T005 [P] Implement Task validation for description length (256 chars) and character set
- [X] T006 Create TaskList class in src/todo_cli/task_list.py with storage and basic operations
- [X] T007 Implement error handling infrastructure with "Error: [message]" format
- [X] T008 [P] Set up basic CLI interface framework in src/todo_cli/cli_interface.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list

**Independent Test**: The application provides a functional "add task" capability that allows users to create tasks and see them in their list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T009 [P] [US1] Unit test for Task creation with valid description in tests/unit/test_task.py
- [X] T010 [P] [US1] Integration test for add task functionality in tests/integration/test_cli_commands.py

### Implementation for User Story 1

- [X] T011 [US1] Implement add_task method in TaskList class in src/todo_cli/task_list.py
- [X] T012 [US1] Implement add command handler in CLI interface in src/todo_cli/cli_interface.py
- [X] T013 [US1] Add validation for empty task descriptions with error message
- [X] T014 [US1] Add sequential ID assignment for new tasks
- [X] T015 [US1] Connect add command to main application loop in src/todo_cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to view all their tasks in a readable format

**Independent Test**: The application displays all tasks in a clear, readable format when requested by the user.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T016 [P] [US2] Unit test for Task string representation in tests/unit/test_task.py
- [X] T017 [P] [US2] Integration test for list tasks functionality in tests/integration/test_cli_commands.py

### Implementation for User Story 2

- [X] T018 [P] [US2] Implement list_tasks method in TaskList class in src/todo_cli/task_list.py
- [X] T019 [US2] Implement list command handler in CLI interface in src/todo_cli/cli_interface.py
- [X] T020 [US2] Format task display with ID, description, and status
- [X] T021 [US2] Handle empty task list case with appropriate message
- [X] T022 [US2] Connect list command to main application loop in src/todo_cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Enable users to mark tasks as complete or incomplete to track progress

**Independent Test**: The application allows users to change the completion status of tasks and reflects this status in the display.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [X] T023 [P] [US5] Unit test for Task status update in tests/unit/test_task.py
- [X] T024 [P] [US5] Integration test for mark complete/incomplete functionality in tests/integration/test_cli_commands.py

### Implementation for User Story 5

- [X] T025 [P] [US5] Implement mark_complete and mark_incomplete methods in TaskList class in src/todo_cli/task_list.py
- [X] T026 [US5] Implement complete command handler in CLI interface in src/todo_cli/cli_interface.py
- [X] T027 [US5] Implement incomplete command handler in CLI interface in src/todo_cli/cli_interface.py
- [X] T028 [US5] Add validation for invalid task IDs with error message
- [X] T029 [US5] Connect complete/incomplete commands to main application loop in src/todo_cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, and 5 should all work independently

---

## Phase 6: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to delete tasks that are no longer needed

**Independent Test**: The application allows users to remove tasks from their list and confirms the deletion.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T030 [P] [US4] Unit test for Task deletion in tests/unit/test_task_list.py
- [X] T031 [P] [US4] Integration test for delete task functionality in tests/integration/test_cli_commands.py

### Implementation for User Story 4

- [X] T032 [P] [US4] Implement delete_task method in TaskList class in src/todo_cli/task_list.py
- [X] T033 [US4] Implement delete command handler in CLI interface in src/todo_cli/cli_interface.py
- [X] T034 [US4] Add validation for invalid task IDs with error message
- [X] T035 [US4] Add confirmation or feedback for successful deletion
- [X] T036 [US4] Connect delete command to main application loop in src/todo_cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, 4, and 5 should all work independently

---

## Phase 7: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to update their existing tasks to modify task details

**Independent Test**: The application allows users to modify existing tasks and confirms the update was successful.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T037 [P] [US3] Unit test for Task update functionality in tests/unit/test_task_list.py
- [X] T038 [P] [US3] Integration test for update task functionality in tests/integration/test_cli_commands.py

### Implementation for User Story 3

- [X] T039 [P] [US3] Implement update_task method in TaskList class in src/todo_cli/task_list.py
- [X] T040 [US3] Implement update command handler in CLI interface in src/todo_cli/cli_interface.py
- [X] T041 [US3] Add validation for invalid task IDs with error message
- [X] T042 [US3] Add validation for updated description length and character set
- [X] T043 [US3] Connect update command to main application loop in src/todo_cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T044 [P] Add comprehensive help system in src/todo_cli/cli_interface.py
- [X] T045 Add proper command parsing with error handling for unknown commands
- [X] T046 [P] Improve user experience with clear prompts and feedback
- [X] T047 [P] Add graceful exit functionality (Ctrl+C, quit command)
- [X] T048 [P] Documentation updates in README.md
- [X] T049 Code cleanup and refactoring
- [X] T050 [P] Run comprehensive tests to verify all functionality

## Constitution Compliance Checks

**Purpose**: Verification that all tasks adhere to project principles

- [X] T051 Verify all code was generated using Claude Code (no manual coding except config files)
- [X] T052 Confirm spec-driven approach was followed (spec → plan → tasks → implement)
- [X] T053 Validate that tests were written before implementation (TDD)
- [X] T054 Ensure clean architecture principles were maintained
- [X] T055 Verify that all prompts and specs are properly documented for transparency

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in priority order (P1 → P2)
  - US1, US2, US5 (P1) can run in parallel after foundational phase
  - US4, US3 (P2) can run in parallel after higher priority stories
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US5 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US5 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all P1 user stories (US1, US2, US5) can start in parallel
- Once P1 stories are complete, P2 stories (US4, US3) can start in parallel
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task creation with valid description in tests/unit/test_task.py"
Task: "Integration test for add task functionality in tests/integration/test_cli_commands.py"

# Launch implementation tasks for User Story 1:
Task: "Implement add_task method in TaskList class in src/todo_cli/task_list.py"
Task: "Implement add command handler in CLI interface in src/todo_cli/cli_interface.py"
```

---

## Implementation Strategy

### MVP First (User Stories 1, 2, 5 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Tasks)
4. Complete Phase 4: User Story 2 (View Task List)
5. Complete Phase 5: User Story 5 (Mark Complete/Incomplete)
6. **STOP and VALIDATE**: Test core functionality independently
7. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (Basic add!)
3. Add User Story 2 → Test independently → Deploy/Demo (View added!)
4. Add User Story 5 → Test independently → Deploy/Demo (Core functionality!)
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 3 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Add Tasks)
   - Developer B: User Story 2 (View List)
   - Developer C: User Story 5 (Mark Complete/Incomplete)
3. After P1 stories complete:
   - Developer A: User Story 4 (Delete Tasks)
   - Developer B: User Story 3 (Update Tasks)
4. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence