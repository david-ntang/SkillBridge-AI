 
/* ==========================================
   SkillBridge AI - Main JavaScript
========================================== */

document.addEventListener("DOMContentLoaded", function () {
    "use strict";

    // 1. HELPER FUNCTIONS

    const $ = (id) => document.getElementById(id);

    function readStorage(key, fallback = []) {
        try {
            const saved = localStorage.getItem(key);
            return saved === null ? fallback : JSON.parse(saved);
        } catch (error) {
            console.error(`Error reading ${key}:`, error);
            return fallback;
        }
    }

    function writeStorage(key, value) {
        try {
            localStorage.setItem(key, JSON.stringify(value));
            return true;
        } catch (error) {
            console.error(`Error saving ${key}:`, error);
            return false;
        }
    }

    function message(id, text) {
        const target = $(id);
        if (target) target.textContent = text;
    }

    function element(tag, text, className) {
        const node = document.createElement(tag);
        if (text !== undefined) node.textContent = text;
        if (className) node.className = className;
        return node;
    }

    async function apiRequest(url, options = {}) {
        const response = await fetch(url, {
            ...options,
            headers: {
                ...(options.body ? { "Content-Type": "application/json" } : {}),
                ...(options.headers || {})
            }
        });

        const data = await response.json().catch(() => ({}));

        if (!response.ok) {
            throw new Error(
                data.error || `Request failed with status ${response.status}.`
            );
        }

        return data;
    }

    function askToDelete(name) {
        return window.confirm(`Are you sure you want to delete "${name}"?`);
    }

    // 2. START LEARNING BUTTON

    const startButton = $("startLearningButton") || $("startButton");

    startButton?.addEventListener("click", function () {
        $("learning-goals")?.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });
    });

    // 3. LEARNING GOALS

    const goalInput = $("goalInput");
    const saveGoalButton = $("saveGoalButton");
    const deleteGoalButton = $("deleteGoalButton");
    const learningGoalForm = $("learningGoalForm");
    const learningGoalTitle = $("learningGoalTitle");
    const learningGoalDescription = $("learningGoalDescription");
    const learningGoalList = $("learningGoalsList");

    let allLearningGoals = [];
    let goalsLoaded = false;

    async function loadLearningGoals() {
        try {
            const goals = await apiRequest("/api/goals");
            allLearningGoals = Array.isArray(goals) ? goals : [];
            goalsLoaded = true;

            displayLearningGoals();
            updateDashboardStats();
            return allLearningGoals;
        } catch (error) {
            goalsLoaded = false;
            console.error("Could not load goals:", error);
            message("learningGoalMessage", error.message);
            message("welcomeMessage", "Could not load goals. Please try again.");
            updateDashboardStats();
            return null;
        }
    }

    async function loadOriginalGoal() {
        try {
            const goals = await apiRequest("/api/goals");
            allLearningGoals = Array.isArray(goals) ? goals : [];
            goalsLoaded = true;

            const currentGoal = allLearningGoals[0] || null;

            if (goalInput) {
                goalInput.value = currentGoal ? currentGoal.title : "";
            }

            message(
                "welcomeMessage",
                currentGoal
                    ? `Welcome back! Your current learning goal is ${currentGoal.title}.`
                    : "Welcome to SkillBridge AI! Start by creating your learning goal."
            );

            updateDashboardStats();
        } catch (error) {
            console.error("Could not load the current goal:", error);
            message("welcomeMessage", "Unable to load your learning goals.");
        }
    }

    async function createGoal(title, description = "") {
        return apiRequest("/api/goals", {
            method: "POST",
            body: JSON.stringify({ title, description })
        });
    }

    async function updateGoal(goalId, changes) {
        return apiRequest(`/api/goals/${goalId}`, {
            method: "PATCH",
            body: JSON.stringify(changes)
        });
    }

    async function removeGoal(goalId) {
        return apiRequest(`/api/goals/${goalId}`, {
            method: "DELETE"
        });
    }

    if (saveGoalButton && goalInput) {
        saveGoalButton.addEventListener("click", async function () {
            const title = goalInput.value.trim();

            if (!title) {
                message("welcomeMessage", "Please enter a learning goal.");
                return;
            }

            saveGoalButton.disabled = true;

            try {
                const result = await createGoal(title);

                message(
                    "welcomeMessage",
                    result.message || `Learning goal saved: ${result.title || title}`
                );

                await loadLearningGoals();
                await loadOriginalGoal();
            } catch (error) {
                console.error("Could not save goal:", error);
                message("welcomeMessage", error.message);
            } finally {
                saveGoalButton.disabled = false;
            }
        });
    }

    if (deleteGoalButton && goalInput) {
        deleteGoalButton.addEventListener("click", async function () {
            const title = goalInput.value.trim();

            if (!title) {
                message("welcomeMessage", "Enter the goal you want to delete.");
                return;
            }

            try {
                const goals = await apiRequest("/api/goals");
                const goal = goals.find(item => item.title === title);

                if (!goal) {
                    message("welcomeMessage", "That saved goal was not found.");
                    return;
                }

                if (!askToDelete(goal.title)) return;

                await removeGoal(goal.id);

                message("welcomeMessage", "Learning goal deleted successfully.");

                await loadLearningGoals();
                await loadOriginalGoal();
            } catch (error) {
                console.error("Could not delete goal:", error);
                message("welcomeMessage", error.message);
            }
        });
    }

    function displayLearningGoals() {
        if (!learningGoalList) return;

        learningGoalList.replaceChildren();

        if (!allLearningGoals.length) {
            learningGoalList.appendChild(
                element("li", "No learning goals yet. Add your first goal.")
            );
            return;
        }

        allLearningGoals.forEach(function (goal) {
            const card = element("li", undefined, "learning-goal-card");

            const title = element(
                "h3",
                goal.completed ? `${goal.title} (Completed)` : goal.title
            );

            const details = document.createElement("details");
            const summary = element("summary", "View Goal Details");
            const description = element(
                "p",
                goal.description || "No description provided."
            );
            const status = element(
                "p",
                goal.completed ? "Status: Completed" : "Status: In progress"
            );

            details.append(summary, description, status);

            const completeButton = element(
                "button",
                goal.completed ? "Mark Incomplete" : "Mark Completed"
            );
            completeButton.type = "button";

            completeButton.addEventListener("click", async function () {
                completeButton.disabled = true;

                try {
                    await updateGoal(goal.id, {
                        completed: !goal.completed
                    });

                    await loadLearningGoals();
                    message("learningGoalMessage", "Goal progress updated.");
                } catch (error) {
                    message("learningGoalMessage", error.message);
                    completeButton.disabled = false;
                }
            });

            const editButton = element("button", "Edit Goal");
            editButton.type = "button";

            editButton.addEventListener("click", async function () {
                const newTitle = prompt("Edit your goal title:", goal.title);

                if (newTitle === null) return;

                if (!newTitle.trim()) {
                    message("learningGoalMessage", "Goal title cannot be empty.");
                    return;
                }

                const newDescription = prompt(
                    "Edit your goal description:",
                    goal.description || ""
                );

                if (newDescription === null) return;

                editButton.disabled = true;

                try {
                    await updateGoal(goal.id, {
                        title: newTitle.trim(),
                        description: newDescription.trim()
                    });

                    await loadLearningGoals();
                    message("learningGoalMessage", "Goal updated successfully.");
                } catch (error) {
                    message("learningGoalMessage", error.message);
                } finally {
                    editButton.disabled = false;
                }
            });

            const deleteButton = element("button", "Delete Goal");
            deleteButton.type = "button";

            deleteButton.addEventListener("click", async function () {
                if (!askToDelete(goal.title)) return;

                deleteButton.disabled = true;

                try {
                    await removeGoal(goal.id);

                    message(
                        "learningGoalMessage",
                        "Learning goal deleted successfully."
                    );

                    await loadLearningGoals();
                    await loadOriginalGoal();
                } catch (error) {
                    message("learningGoalMessage", error.message);
                    deleteButton.disabled = false;
                }
            });

            card.append(
                title,
                details,
                completeButton,
                editButton,
                deleteButton
            );

            learningGoalList.appendChild(card);
        });
    }

    if (learningGoalForm) {
        learningGoalForm.addEventListener("submit", async function (event) {
            event.preventDefault();

            const title = learningGoalTitle?.value.trim() || "";
            const description = learningGoalDescription?.value.trim() || "";

            if (!title) {
                message(
                    "learningGoalMessage",
                    "Please enter a learning goal title."
                );
                return;
            }

            const button = learningGoalForm.querySelector(
                'button[type="submit"]'
            );

            if (button) button.disabled = true;

            try {
                await createGoal(title, description);
                learningGoalForm.reset();

                message(
                    "learningGoalMessage",
                    "Learning goal saved successfully."
                );

                await loadLearningGoals();
                await loadOriginalGoal();
            } catch (error) {
                console.error("Could not create goal:", error);
                message("learningGoalMessage", error.message);
            } finally {
                if (button) button.disabled = false;
            }
        });
    }



    // 4. STUDY NOTES - SQLITE THROUGH FLASK

    const notesInput = $("notesInput");
    const noteTitle = $("noteTitle");
    const notesList = $("savedNotesList");
    const notesSearch = $("searchNotesInput");

    const saveNotesButton = $("saveNotesButton");
    const updateNoteButton = $("updateNoteButton");
    const newNoteButton = $("newNoteButton");
    const clearNotesButton = $("clearNotesButton");
    const downloadNotesButton = $("downloadNotesButton");
    const copyNotesButton = $("copyNotesButton");

    let currentNoteId = null;
    let allNotes = [];
    let notesLoaded = false;

    const legacyNotes = readStorage("allStudyNotes", []);
    const migrationKey = "skillBridgeMigratedNoteIds";

    async function migrateLegacyNotes() {
        if (!Array.isArray(legacyNotes) || legacyNotes.length === 0) return;

        const migratedIds = readStorage(migrationKey, []);
        let importedCount = 0;
        let failedCount = 0;

        for (const oldNote of legacyNotes) {
            if (!oldNote || oldNote.id === undefined || oldNote.id === null) {
                failedCount++;
                continue;
            }

            const oldId = String(oldNote.id);
            if (migratedIds.includes(oldId)) continue;

            const title = typeof oldNote.title === "string"
                ? oldNote.title.trim() : "";

            const content = typeof oldNote.content === "string"
                ? oldNote.content.trim() : "";

            if (!title || !content) {
                failedCount++;
                continue;
            }

            try {
                await apiRequest("/api/notes", {
                    method: "POST",
                    body: JSON.stringify({ title, content })
                });

                migratedIds.push(oldId);

                if (!writeStorage(migrationKey, migratedIds)) {
                    failedCount++;
                    break;
                }

                importedCount++;
            } catch (error) {
                failedCount++;
                console.error(`Could not import legacy note "${title}":`, error);
            }
        }

        if (importedCount > 0) {
            message("notesMessage", `${importedCount} old note(s) imported into the database.`);
        }

        if (failedCount > 0) {
            message(
                "notesMessage",
                "Some old notes could not be imported. Your original browser-saved notes have been kept."
            );
        }
    }

    async function loadNotes() {
        try {
            await apiRequest("/api/notes");
            await migrateLegacyNotes();

            const notes = await apiRequest("/api/notes");
            allNotes = Array.isArray(notes) ? notes : [];
            notesLoaded = true;

            displayNotes();
            return allNotes;
        } catch (error) {
            notesLoaded = false;
            console.error("Could not load study notes:", error);

            message(
                "notesMessage",
                `Could not load notes from the database: ${error.message}`
            );

            updateDashboardStats();
            return null;
        }
    }

    async function createNote(title, content) {
        return apiRequest("/api/notes", {
            method: "POST",
            body: JSON.stringify({ title, content })
        });
    }

    async function updateNote(noteId, title, content) {
        return apiRequest(`/api/notes/${noteId}`, {
            method: "PUT",
            body: JSON.stringify({ title, content })
        });
    }

    async function deleteNote(noteId) {
        return apiRequest(`/api/notes/${noteId}`, {
            method: "DELETE"
        });
    }

    function updateWordCount() {
        const content = notesInput?.value || "";
        const trimmed = content.trim();
        const words = trimmed ? trimmed.split(/\s+/).length : 0;

        message("wordCount", `Words: ${words}`);
        message("characterCount", `Characters: ${content.length}`);
    }

    function clearNoteEditor() {
        currentNoteId = null;

        if (noteTitle) noteTitle.value = "";
        if (notesInput) notesInput.value = "";

        updateWordCount();
        message("lastSavedMessage", "");

        updateNoteButton?.setAttribute("disabled", "");
    }

    function displayNotes() {
        if (!notesList) {
            updateDashboardStats();
            return;
        }

        notesList.replaceChildren();

        const search = (notesSearch?.value || "").trim().toLowerCase();

        const filtered = allNotes.filter(function (note) {
            return (
                (note.title || "").toLowerCase().includes(search) ||
                (note.content || "").toLowerCase().includes(search)
            );
        });

        if (!filtered.length) {
            notesList.appendChild(
                element(
                    "li",
                    search
                        ? "No notes match your search."
                        : notesLoaded
                            ? "No saved notes yet."
                            : "Loading saved notes..."
                )
            );

            updateDashboardStats();
            return;
        }

        filtered.forEach(function (note) {
            const item = element("li", undefined, "saved-note");
            const title = element("h3", note.title);
            const content = note.content || "";

            const preview = element(
                "p",
                content.length > 120 ? `${content.slice(0, 120)}...` : content
            );

            const openButton = element("button", "Open / Edit");
            openButton.type = "button";

            openButton.addEventListener("click", function () {
                currentNoteId = note.id;

                if (noteTitle) noteTitle.value = note.title;
                if (notesInput) notesInput.value = note.content;

                updateWordCount();
                message("notesMessage", "Note opened for editing.");
                updateNoteButton?.removeAttribute("disabled");

                notesInput?.scrollIntoView({
                    behavior: "smooth",
                    block: "center"
                });
            });

            const deleteButton = element("button", "Delete Note");
            deleteButton.type = "button";

            deleteButton.addEventListener("click", async function () {
                if (!askToDelete(note.title)) return;

                deleteButton.disabled = true;

                try {
                    await deleteNote(note.id);

                    if (String(currentNoteId) === String(note.id)) {
                        clearNoteEditor();
                    }

                    await loadNotes();
                    message("notesMessage", "Note deleted successfully.");
                } catch (error) {
                    console.error("Could not delete note:", error);
                    message("notesMessage", error.message);
                    deleteButton.disabled = false;
                }
            });

            item.append(title, preview, openButton, deleteButton);
            notesList.appendChild(item);
        });

        updateDashboardStats();
    }

    saveNotesButton?.addEventListener("click", async function () {
        const title = noteTitle?.value.trim() || "";
        const content = notesInput?.value.trim() || "";

        if (!title || !content) {
            message("notesMessage", "Please enter a note title and content.");
            return;
        }

        saveNotesButton.disabled = true;

        try {
            const result = await createNote(title, content);
            currentNoteId = result.id;

            await loadNotes();
            updateNoteButton?.removeAttribute("disabled");

            message("notesMessage", "Note saved successfully.");
            message("lastSavedMessage", `Last saved: ${new Date().toLocaleString()}`);
        } catch (error) {
            console.error("Could not save note:", error);
            message("notesMessage", error.message);
        } finally {
            saveNotesButton.disabled = false;
        }
    });

    updateNoteButton?.addEventListener("click", async function () {
        if (currentNoteId === null) {
            message("notesMessage", "Open a saved note before updating it.");
            return;
        }

        const title = noteTitle?.value.trim() || "";
        const content = notesInput?.value.trim() || "";

        if (!title || !content) {
            message("notesMessage", "Please enter a note title and content.");
            return;
        }

        updateNoteButton.disabled = true;

        try {
            await updateNote(currentNoteId, title, content);
            await loadNotes();

            message("notesMessage", "Note updated successfully.");
            message("lastSavedMessage", `Last saved: ${new Date().toLocaleString()}`);
        } catch (error) {
            console.error("Could not update note:", error);
            message("notesMessage", error.message);
        } finally {
            updateNoteButton.removeAttribute("disabled");
        }
    });

    newNoteButton?.addEventListener("click", function () {
        clearNoteEditor();
        message("notesMessage", "Ready to create a new note.");
    });

    clearNotesButton?.addEventListener("click", async function () {
        if (!confirm("Delete all saved notes from the database? This cannot be undone.")) {
            return;
        }

        clearNotesButton.disabled = true;

        try {
            await apiRequest("/api/notes", { method: "DELETE" });

            clearNoteEditor();
            await loadNotes();

            message("notesMessage", "All database notes have been deleted.");
        } catch (error) {
            console.error("Could not clear notes:", error);
            message("notesMessage", error.message);
        } finally {
            clearNotesButton.disabled = false;
        }
    });

    downloadNotesButton?.addEventListener("click", function () {
        const title = noteTitle?.value.trim() || "";
        const content = notesInput?.value || "";

        if (!title || !content.trim()) {
            message("notesMessage", "Enter a note title and content first.");
            return;
        }

        const blob = new Blob([`${title}\n\n${content}`], {
            type: "text/plain;charset=utf-8"
        });

        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");

        link.href = url;
        link.download = `${title.replace(/[\\/:*?"<>|]/g, "_")}.txt`;

        document.body.appendChild(link);
        link.click();
        link.remove();

        URL.revokeObjectURL(url);
        message("notesMessage", "Your note download has started.");
    });

    copyNotesButton?.addEventListener("click", async function () {
        const title = noteTitle?.value.trim() || "";
        const content = notesInput?.value || "";

        if (!content.trim()) {
            message("notesMessage", "There is no note content to copy.");
            return;
        }

        try {
            await navigator.clipboard.writeText(`${title}\n\n${content}`);
            message("notesMessage", "Note copied successfully.");
        } catch (error) {
            console.error("Copy failed:", error);
            message("notesMessage", "Copy failed. Please copy the text manually.");
        }
    });

    notesInput?.addEventListener("input", updateWordCount);
    notesSearch?.addEventListener("input", displayNotes);


    // 5. LEARNING RESOURCES - SQLITE THROUGH FLASK

    const resourceForm = $("resourceForm");
    const resourcesList = $("savedResourcesList");

    const legacyResources = readStorage("allLearningResources", []);
    const resourceMigrationKey = "skillBridgeMigratedResourceIds";

    let allResources = [];
    let resourcesLoaded = false;

    async function migrateLegacyResources() {
        if (!Array.isArray(legacyResources) || legacyResources.length === 0) return;

        const migratedIds = readStorage(resourceMigrationKey, []);
        let importedCount = 0;
        let failedCount = 0;

        for (const oldResource of legacyResources) {
            if (!oldResource || oldResource.id === undefined || oldResource.id === null) {
                failedCount++;
                continue;
            }

            const oldId = String(oldResource.id);
            if (migratedIds.includes(oldId)) continue;

            const title = typeof oldResource.title === "string"
                ? oldResource.title.trim() : "";

            const url = typeof oldResource.url === "string"
                ? oldResource.url.trim() : "";

            const description = typeof oldResource.topic === "string"
                ? oldResource.topic.trim() : "General";

            if (!title || !url) {
                failedCount++;
                continue;
            }

            try {
                await apiRequest("/api/resources", {
                    method: "POST",
                    body: JSON.stringify({
                        title,
                        url,
                        description: description || "General"
                    })
                });

                migratedIds.push(oldId);

                if (!writeStorage(resourceMigrationKey, migratedIds)) {
                    failedCount++;
                    break;
                }

                importedCount++;
            } catch (error) {
                failedCount++;
                console.error(`Could not import resource "${title}":`, error);
            }
        }

        if (importedCount > 0) {
            message("resourceMessage", `${importedCount} old resource(s) imported into the database.`);
        }

        if (failedCount > 0) {
            message(
                "resourceMessage",
                "Some old resources could not be imported. Your original browser-saved resources have been kept."
            );
        }
    }

    async function loadResources() {
        try {
            await apiRequest("/api/resources");
            await migrateLegacyResources();

            const resources = await apiRequest("/api/resources");
            allResources = Array.isArray(resources) ? resources : [];
            resourcesLoaded = true;

            displayResources();
            updateDashboardStats();

            return allResources;
        } catch (error) {
            resourcesLoaded = false;
            console.error("Could not load learning resources:", error);

            message(
                "resourceMessage",
                `Could not load resources from the database: ${error.message}`
            );

            displayResources();
            updateDashboardStats();
            return null;
        }
    }

    function displayResources() {
        if (!resourcesList) {
            updateDashboardStats();
            return;
        }

        resourcesList.replaceChildren();

        if (!resourcesLoaded) {
            resourcesList.appendChild(element("li", "Loading saved resources..."));
            updateDashboardStats();
            return;
        }

        if (!allResources.length) {
            resourcesList.appendChild(element("li", "No learning resources saved yet."));
            updateDashboardStats();
            return;
        }

        allResources.forEach(function (resource) {
            const item = element("li", undefined, "saved-resource");
            const title = element("h3", resource.title);
            const topic = element("p", `Topic: ${resource.description || "General"}`);

            const link = element("a", "Open Resource");
            link.href = resource.url;
            link.target = "_blank";
            link.rel = "noopener noreferrer";

            const deleteButton = element("button", "Delete Resource");
            deleteButton.type = "button";

            deleteButton.addEventListener("click", async function () {
                if (!askToDelete(resource.title)) return;

                deleteButton.disabled = true;

                try {
                    await apiRequest(`/api/resources/${resource.id}`, {
                        method: "DELETE"
                    });

                    await loadResources();
                    message("resourceMessage", "Resource deleted successfully.");
                } catch (error) {
                    console.error("Could not delete resource:", error);
                    message("resourceMessage", error.message);
                    deleteButton.disabled = false;
                }
            });

            item.append(title, topic, link, deleteButton);
            resourcesList.appendChild(item);
        });

        updateDashboardStats();
    }

    if (resourceForm) {
        resourceForm.addEventListener("submit", async function (event) {
            event.preventDefault();

            const title = $("resourceTitle")?.value.trim() || "";
            const rawUrl = $("resourceUrl")?.value.trim() || "";
            const topic = $("resourceTopic")?.value.trim() || "";

            if (!title || !rawUrl) {
                message("resourceMessage", "Enter a resource title and URL.");
                return;
            }

            let parsedUrl;

            try {
                parsedUrl = new URL(rawUrl);
            } catch (error) {
                message("resourceMessage", "Enter a valid URL, including https://.");
                return;
            }

            if (!["https:", "http:"].includes(parsedUrl.protocol)) {
                message("resourceMessage", "Only HTTP and HTTPS links are allowed.");
                return;
            }

            const submitButton = resourceForm.querySelector('button[type="submit"]');
            if (submitButton) submitButton.disabled = true;

            try {
                await apiRequest("/api/resources", {
                    method: "POST",
                    body: JSON.stringify({
                        title,
                        url: parsedUrl.href,
                        description: topic || "General"
                    })
                });

                resourceForm.reset();
                await loadResources();
                message("resourceMessage", "Resource saved successfully.");
            } catch (error) {
                console.error("Could not save resource:", error);
                message("resourceMessage", error.message);
            } finally {
                if (submitButton) submitButton.disabled = false;
            }
        });
    }


    // 6. DAILY PROGRESS TRACKER

    const progressTasks = Array.from(
        document.querySelectorAll(".progressTask")
    );

    function updateProgress() {
        const completed = progressTasks.filter(task => task.checked).length;
        const total = progressTasks.length;

        const percentage = total
            ? Math.round((completed / total) * 100)
            : 0;

        message("progressMessage", `Completed: ${completed} of ${total} tasks`);
        message("progressPercentage", `${percentage}% completed`);
        message("dashboardProgress", `${percentage}%`);

        const fill = $("progressFill");

        if (fill) {
            fill.style.width = `${percentage}%`;
            fill.setAttribute("role", "progressbar");
            fill.setAttribute("aria-valuemin", "0");
            fill.setAttribute("aria-valuemax", "100");
            fill.setAttribute("aria-valuenow", String(percentage));
        }

        const saved = progressTasks
            .map((task, index) => task.checked ? index : null)
            .filter(index => index !== null);

        writeStorage("skillBridgeProgress", saved);
    }

    const savedProgress = readStorage("skillBridgeProgress", []);

    progressTasks.forEach(function (task, index) {
        task.checked = savedProgress.includes(index);
        task.addEventListener("change", updateProgress);
    });

    $("resetProgressButton")?.addEventListener("click", function () {
        progressTasks.forEach(task => {
            task.checked = false;
        });

        updateProgress();
        message("progressMessage", "Your daily progress has been reset.");
    });


    // 7. DASHBOARD STATISTICS

    function updateDashboardStats() {
        const totalGoals = $("totalGoals");
        const completedGoals = $("completedGoals");
        const totalNotes = $("totalNotes");
        const totalResources = $("totalResources");

        if (totalGoals) {
            totalGoals.textContent = goalsLoaded ? allLearningGoals.length : "—";
        }

        if (completedGoals) {
            completedGoals.textContent = goalsLoaded
                ? allLearningGoals.filter(goal => goal.completed).length
                : "—";
        }

        if (totalNotes) {
            totalNotes.textContent = notesLoaded ? allNotes.length : "—";
        }

        if (totalResources) {
            totalResources.textContent = resourcesLoaded ? allResources.length : "—";
        }

        updateProgress();
    }


    // 8. INITIALIZE

    updateNoteButton?.setAttribute("disabled", "");

    updateWordCount();
    loadNotes();
    loadResources();
    updateProgress();
    updateDashboardStats();

    loadLearningGoals();
    loadOriginalGoal();

});

// PART 2 ENDS HERE. PART 3 GOES BELOW THIS LINE.



/* ==========================================
   SKILLBRIDGE AI LEARNING ASSISTANT
========================================== */

const assistantForm = document.getElementById("assistantForm");
const assistantQuestion = document.getElementById("assistantQuestion");
const assistantChat = document.getElementById("assistantChat");
const assistantMessage = document.getElementById("assistantMessage");
const askAssistantButton = document.getElementById("askAssistantButton");

if (
    assistantForm &&
    assistantQuestion &&
    assistantChat &&
    assistantMessage &&
    askAssistantButton
) {
    function addAssistantMessage(sender, text, className) {
        const messageContainer = document.createElement("div");
        messageContainer.className = className;

        const heading = document.createElement("strong");
        heading.textContent = sender + ":";

        const content = document.createElement("div");
        content.className = "assistant-message-content";

        if (
            className === "assistant-message" &&
            typeof marked !== "undefined" &&
            typeof DOMPurify !== "undefined"
        ) {
            const html = marked.parse(text || "");
            content.innerHTML = DOMPurify.sanitize(html);
        } else {
            content.textContent = text;
        }

        messageContainer.appendChild(heading);
        messageContainer.appendChild(content);
        assistantChat.appendChild(messageContainer);

        assistantChat.scrollTop = assistantChat.scrollHeight;
    }

    assistantForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const question = assistantQuestion.value.trim();

        if (!question) {
            assistantMessage.textContent = "Please enter a question.";
            return;
        }

        addAssistantMessage("You", question, "user-message");

        assistantQuestion.value = "";
        assistantMessage.textContent = "Thinking...";
        askAssistantButton.disabled = true;

        try {
            const response = await fetch("/api/assistant", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    question: question,
                    previousQuestion: window.lastLearningQuestion || ""
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.error || "The assistant could not process your question."
                );
            }

            window.lastLearningQuestion = question;

            addAssistantMessage(
                "Learning Assistant",
                data.answer || "Sorry, I couldn't generate an answer.",
                "assistant-message"
            );

            assistantMessage.textContent = "";

        } catch (error) {
            console.error("Learning Assistant error:", error);

            assistantMessage.textContent =
                "Sorry, something went wrong. Please try again.";

        } finally {
            askAssistantButton.disabled = false;
            assistantQuestion.focus();
        }
    });
}

/* Send assistant questions with Enter.
   Use Shift + Enter to create a new line. */

if (assistantQuestion && assistantForm) {
    assistantQuestion.addEventListener("keydown", function (event) {
        if (
            event.key === "Enter" &&
            !event.shiftKey &&
            !event.isComposing
        ) {
            event.preventDefault();

            if (typeof assistantForm.requestSubmit === "function") {
                assistantForm.requestSubmit();
            }
        }
    });
}


/* ==========================================
   CAREER ASSISTANT
========================================== */

const careerAssistantForm = document.getElementById("careerAssistantForm");

if (careerAssistantForm) {
    careerAssistantForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const task = document.getElementById("careerTask").value;
        const details = document.getElementById("careerDetails").value.trim();
        const message = document.getElementById("careerAssistantMessage");
        const button = document.getElementById("careerAssistantButton");
        const result = document.getElementById("careerAssistantResult");
        const answer = document.getElementById("careerAssistantAnswer");

        if (!task) {
            message.textContent = "Please choose a career service.";
            result.hidden = true;
            return;
        }

        message.textContent = "Preparing your career advice...";
        button.disabled = true;
        result.hidden = true;

        try {
            const response = await fetch("/api/career-assistant", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    task: task,
                    details: details
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.error || "Unable to get career advice."
                );
            }

            const cleanAnswer = data.answer
                .replace(/\\([#*_`])/g, "$1")
                .replace(/^\s*```(?:markdown|md)?\s*/i, "")
                .replace(/\s*```\s*$/i, "")
                .trim();

            if (typeof marked !== "undefined" && typeof DOMPurify !== "undefined") {
                answer.innerHTML = DOMPurify.sanitize(
                    marked.parse(cleanAnswer)
                );
            } else {
                answer.textContent = cleanAnswer;
            }

            result.hidden = false;
            message.textContent = "Your career advice is ready!";

        } catch (error) {
            message.textContent =
                "Something went wrong: " + error.message;

        } finally {
            button.disabled = false;
        }
    });
}

/* ==========================================
   CAREER ASSISTANT ACTION BUTTONS
========================================== */

const copyCareerAnswerButton = document.getElementById(
    "copyCareerAnswerButton"
);

const clearCareerFormButton = document.getElementById(
    "clearCareerFormButton"
);

if (copyCareerAnswerButton) {
    copyCareerAnswerButton.addEventListener("click", async function () {
        const answer = document.getElementById(
            "careerAssistantAnswer"
        ).textContent;

        if (!answer.trim()) {
            document.getElementById("careerAssistantMessage").textContent =
                "There is no answer to copy yet.";
            return;
        }

        try {
            await navigator.clipboard.writeText(answer);

            document.getElementById("careerAssistantMessage").textContent =
                "Career advice copied successfully!";
        } catch (error) {
            document.getElementById("careerAssistantMessage").textContent =
                "Copy failed. Please select and copy the answer manually.";
        }
    });
}

if (clearCareerFormButton) {
    clearCareerFormButton.addEventListener("click", function () {
        document.getElementById("careerAssistantForm").reset();

        document.getElementById("careerAssistantAnswer").textContent = "";

        document.getElementById("careerAssistantResult").hidden = true;

        document.getElementById("careerAssistantMessage").textContent =
            "Form cleared. You can start a new request.";
    });
}

/* ==========================================
   DOWNLOAD CAREER ASSISTANT DOCUMENT
========================================== */

const downloadCareerAnswerButton = document.getElementById(
    "downloadCareerAnswerButton"
);

if (downloadCareerAnswerButton) {
    downloadCareerAnswerButton.addEventListener("click", function () {
        const answerElement = document.getElementById(
            "careerAssistantAnswer"
        );

        const careerTask = document.getElementById("careerTask");
        const careerMessage = document.getElementById(
            "careerAssistantMessage"
        );

        const answer = answerElement?.innerText.trim() || "";

        if (!answer) {
            if (careerMessage) {
                careerMessage.textContent =
                    "Generate a career document before downloading.";
            }
            return;
        }

        const taskNames = {
            cv: "CV_Resume",
            cover_letter: "Cover_Letter",
            interview: "Interview_Practice",
            application_email: "Job_Application_Email",
            skills: "Skills_and_Experience_Guidance"
        };

        const selectedTask = careerTask?.value || "career_document";
        const fileName = (taskNames[selectedTask] || "Career_Document")
            .replace(/[\\/:*?"<>|]/g, "_");

        const blob = new Blob([answer], {
            type: "text/plain;charset=utf-8"
        });

        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");

        link.href = url;
        link.download = `${fileName}.txt`;

        document.body.appendChild(link);
        link.click();
        link.remove();

        setTimeout(function () {
            URL.revokeObjectURL(url);
        }, 1000);

        if (careerMessage) {
            careerMessage.textContent =
                "Your document download has started.";
        }
    });
}

/* ==========================================
   SKILLBRIDGE AI: WORD AND PDF DOWNLOADS
========================================== */

function downloadCareerFile(endpoint, fallbackFilename) {
    const answerElement = document.getElementById(
        "careerAssistantAnswer"
    );
    const taskElement = document.getElementById("careerTask");
    const messageElement = document.getElementById(
        "careerAssistantMessage"
    );

    const answer = answerElement?.innerText.trim() || "";
    const task = taskElement?.value || "";

    if (!answer) {
        if (messageElement) {
            messageElement.textContent =
                "Please generate a career document first.";
        }
        return;
    }

    if (messageElement) {
        messageElement.textContent = "Preparing your document...";
    }

    fetch(endpoint, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            answer: answer,
            task: task
        })
    })
        .then(async function (response) {
            if (!response.ok) {
                let errorMessage = "Unable to download the document.";

                try {
                    const data = await response.json();
                    errorMessage = data.error || errorMessage;
                } catch (error) {
                    // Keep the fallback error message.
                }

                throw new Error(errorMessage);
            }

            const blob = await response.blob();
            const url = URL.createObjectURL(blob);
            const link = document.createElement("a");

            link.href = url;
            link.download = fallbackFilename;

            document.body.appendChild(link);
            link.click();
            link.remove();

            setTimeout(function () {
                URL.revokeObjectURL(url);
            }, 1000);

            if (messageElement) {
                messageElement.textContent =
                    "Your document download has started.";
            }
        })
        .catch(function (error) {
            console.error("Career document download failed:", error);

            if (messageElement) {
                messageElement.textContent =
                    error.message || "Download failed. Please try again.";
            }
        });
}

const downloadCareerWordButton = document.getElementById(
    "downloadCareerWordButton"
);

if (downloadCareerWordButton) {
    downloadCareerWordButton.addEventListener("click", function () {
        downloadCareerFile(
            "/api/download-career-docx",
            "Career_Document.docx"
        );
    });
}

const downloadCareerPdfButton = document.getElementById(
    "downloadCareerPdfButton"
);

if (downloadCareerPdfButton) {
    downloadCareerPdfButton.addEventListener("click", function () {
        downloadCareerFile(
            "/api/download-career-pdf",
            "Career_Document.pdf"
        );
    });
}



/* ==========================================
   SKILLBRIDGE AI — PYTHON PRACTICE MODE
========================================== */

const pythonQuestionsByLevel = {
    beginner: [
        {
            question: "What does the print() function do in Python?",
            options: [
                "Receives information from the user",
                "Displays information on the screen",
                "Deletes a variable",
                "Stops a program"
            ],
            answer: 1,
            explanation: "The print() function displays information on the screen."
        },
        {
            question: "Which symbol is used to create a comment in Python?",
            options: ["//", "<!-- -->", "#", "**"],
            answer: 2,
            explanation: "Python uses the # symbol to write comments."
        },
        {
            question: "Which of these is a valid variable assignment?",
            options: ["5 = age", "age = 5", "age == 5", "5 age ="],
            answer: 1,
            explanation: "The equals sign assigns a value to a variable."
        },
        {
            question: "What is the result of 5 + 3?",
            options: ["2", "8", "15", "53"],
            answer: 1,
            explanation: "The plus sign adds two numbers. 5 + 3 equals 8."
        },
        {
            question: "Which data type represents True or False?",
            options: ["String", "Integer", "Boolean", "Float"],
            answer: 2,
            explanation: "Boolean values are either True or False."
        },
        {
            question: "Which function gets input from a user?",
            options: ["print()", "input()", "type()", "sum()"],
            answer: 1,
            explanation: "The input() function receives information from the user."
        },
        {
            question: "What is the result of 10 % 3?",
            options: ["3", "1", "0", "10"],
            answer: 1,
            explanation: "The % operator returns the remainder. 10 divided by 3 leaves 1."
        },
        {
            question: "Which symbol is used for multiplication?",
            options: ["x", "*", "/", "+"],
            answer: 1,
            explanation: "Python uses * for multiplication."
        }
    ],

    intermediate: [
        {
            question: "What is the output of range(3)?",
            options: ["1, 2, 3", "0, 1, 2", "0, 1, 2, 3", "3"],
            answer: 1,
            explanation: "range(3) produces 0, 1, and 2. The ending number is not included."
        },
        {
            question: "What does len([10, 20, 30]) return?",
            options: ["2", "3", "30", "60"],
            answer: 1,
            explanation: "len() returns the number of items. This list contains three items."
        },
        {
            question: "What is the output of 7 // 2?",
            options: ["3.5", "4", "3", "1"],
            answer: 2,
            explanation: "The // operator performs floor division, returning 3."
        },
        {
            question: "Which keyword is used to define a function?",
            options: ["function", "define", "def", "fun"],
            answer: 2,
            explanation: "Python uses the def keyword to define a function."
        },
        {
            question: "What does append() do to a list?",
            options: [
                "Removes an item",
                "Adds an item to the end",
                "Sorts the list",
                "Counts the items"
            ],
            answer: 1,
            explanation: "append() adds a new item to the end of a list."
        }
    ],

    advanced: [
        {
            question: "What is the output of [x * 2 for x in range(3)]?",
            options: ["[1, 2, 3]", "[0, 2, 4]", "[2, 4, 6]", "[0, 1, 2]"],
            answer: 1,
            explanation: "This list comprehension doubles each value from range(3): 0, 1, and 2."
        },
        {
            question: "What does a Python dictionary store?",
            options: [
                "Only numbers",
                "Key-value pairs",
                "Only strings",
                "Values without keys"
            ],
            answer: 1,
            explanation: "A dictionary stores information as key-value pairs."
        },
        {
            question: "What is the purpose of try and except?",
            options: [
                "To repeat a loop",
                "To handle errors",
                "To create a class",
                "To import a module"
            ],
            answer: 1,
            explanation: "try and except allow a program to handle exceptions without crashing unexpectedly."
        },
        {
            question: "What does *args allow in a function?",
            options: [
                "Multiple positional arguments",
                "Only one argument",
                "Only keyword arguments",
                "No arguments"
            ],
            answer: 0,
            explanation: "*args allows a function to receive multiple positional arguments."
        },
        {
            question: "Which keyword is used to create a class in Python?",
            options: ["object", "class", "def", "struct"],
            answer: 1,
            explanation: "The class keyword defines a class in Python."
        }
    ]
};

const practiceDifficulty = document.getElementById("practiceDifficulty");
const difficultyLevel = document.getElementById("difficultyLevel");
const startPracticeButton = document.getElementById("startPracticeButton");

const practiceForm = document.getElementById("practiceForm");
const practiceQuestion = document.getElementById("practiceQuestion");
const practiceOptions = document.getElementById("practiceOptions");
const practiceProgress = document.getElementById("practiceProgress");
const practiceFeedback = document.getElementById("practiceFeedback");
const submitPracticeButton = document.getElementById("submitPracticeButton");
const nextPracticeButton = document.getElementById("nextPracticeButton");
const practiceQuestionArea = document.getElementById("practiceQuestionArea");
const practiceResult = document.getElementById("practiceResult");
const practiceScore = document.getElementById("practiceScore");
const practiceRemark = document.getElementById("practiceRemark");
const restartPracticeButton = document.getElementById("restartPracticeButton");

if (
    practiceForm &&
    practiceDifficulty &&
    difficultyLevel &&
    startPracticeButton &&
    practiceQuestion &&
    practiceOptions &&
    practiceProgress &&
    practiceFeedback &&
    submitPracticeButton &&
    nextPracticeButton &&
    practiceQuestionArea &&
    practiceResult &&
    practiceScore &&
    practiceRemark &&
    restartPracticeButton
) {
    let pythonQuestions = [];
    let currentQuestionIndex = 0;
    let practiceCorrectAnswers = 0;
    let questionAnswered = false;
    let selectedLevel = "beginner";

    practiceQuestionArea.hidden = true;
    practiceResult.hidden = true;
    practiceDifficulty.hidden = false;

    function showPracticeQuestion() {
        const currentQuestion = pythonQuestions[currentQuestionIndex];

        practiceQuestion.textContent = currentQuestion.question;
        practiceProgress.textContent =
            `${selectedLevel.charAt(0).toUpperCase() + selectedLevel.slice(1)} — Question ${currentQuestionIndex + 1} of ${pythonQuestions.length}`;

        practiceOptions.innerHTML = "";

        currentQuestion.options.forEach((option, index) => {
            const label = document.createElement("label");
            const radio = document.createElement("input");

            radio.type = "radio";
            radio.name = "practiceAnswer";
            radio.value = index;

            label.appendChild(radio);
            label.appendChild(document.createTextNode(" " + option));

            practiceOptions.appendChild(label);
        });

        practiceFeedback.textContent = "";
        practiceFeedback.className = "";
        submitPracticeButton.hidden = false;
        nextPracticeButton.hidden = true;
        questionAnswered = false;
    }

    function showPracticeResults() {
        practiceQuestionArea.hidden = true;
        practiceResult.hidden = false;

        const percentage = Math.round(
            (practiceCorrectAnswers / pythonQuestions.length) * 100
        );

        practiceScore.textContent =
            `${practiceCorrectAnswers} out of ${pythonQuestions.length} (${percentage}%)`;

        if (percentage === 100) {
            practiceRemark.textContent = "Excellent! You got every question correct!";
        } else if (percentage >= 70) {
            practiceRemark.textContent = "Great work! You have a good understanding of this level.";
        } else if (percentage >= 50) {
            practiceRemark.textContent = "Good effort! Review the explanations and keep practising.";
        } else {
            practiceRemark.textContent = "Keep learning. Review the lessons and try again!";
        }
    }

    startPracticeButton.addEventListener("click", () => {
        selectedLevel = difficultyLevel.value;
        pythonQuestions = pythonQuestionsByLevel[selectedLevel];

        currentQuestionIndex = 0;
        practiceCorrectAnswers = 0;

        practiceDifficulty.hidden = true;
        practiceResult.hidden = true;
        practiceQuestionArea.hidden = false;

        showPracticeQuestion();
    });

    practiceForm.addEventListener("submit", (event) => {
        event.preventDefault();

        if (questionAnswered) return;

        const selectedAnswer = document.querySelector(
            'input[name="practiceAnswer"]:checked'
        );

        if (!selectedAnswer) {
            practiceFeedback.textContent = "Please select an answer first.";
            practiceFeedback.className = "incorrect";
            return;
        }

        const currentQuestion = pythonQuestions[currentQuestionIndex];
        const answer = Number(selectedAnswer.value);

        questionAnswered = true;

        document.querySelectorAll('input[name="practiceAnswer"]').forEach(input => {
            input.disabled = true;
        });

        if (answer === currentQuestion.answer) {
            practiceCorrectAnswers++;
            practiceFeedback.textContent =
                "Correct! " + currentQuestion.explanation;
            practiceFeedback.className = "correct";
        } else {
            practiceFeedback.textContent =
                "Incorrect. " +
                "Correct answer: " +
                currentQuestion.options[currentQuestion.answer] +
                ". " +
                currentQuestion.explanation;
            practiceFeedback.className = "incorrect";
        }

        submitPracticeButton.hidden = true;
        nextPracticeButton.hidden = false;
    });

    nextPracticeButton.addEventListener("click", () => {
        currentQuestionIndex++;

        if (currentQuestionIndex < pythonQuestions.length) {
            showPracticeQuestion();
        } else {
            showPracticeResults();
        }
    });

    restartPracticeButton.addEventListener("click", () => {
        currentQuestionIndex = 0;
        practiceCorrectAnswers = 0;

        practiceResult.hidden = true;
        practiceQuestionArea.hidden = false;

        showPracticeQuestion();
    });
}


// ==========================================
// PYTHON INTERNSHIP ASSESSMENT
// ==========================================

let assessmentQuestions = [];
let currentAssessmentIndex = 0;
let assessmentAnswers = {};

const assessmentLevel = document.getElementById("assessmentLevel");
const startAssessmentButton = document.getElementById("startAssessmentButton");
const assessmentSetup = document.getElementById("assessmentSetup");
const assessmentWorkspace = document.getElementById("assessmentWorkspace");

if (startAssessmentButton) {
    startAssessmentButton.addEventListener("click", startPythonAssessment);
}

async function startPythonAssessment() {
    const level = assessmentLevel.value;

    startAssessmentButton.disabled = true;
    startAssessmentButton.textContent = "Loading questions...";

    try {
        const response = await fetch(
            `/api/assessments/questions?level=${encodeURIComponent(level)}`
        );

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(data.error || "Unable to load questions.");
        }

        assessmentQuestions = data.questions;
        currentAssessmentIndex = 0;
        assessmentAnswers = {};

        if (assessmentQuestions.length === 0) {
            throw new Error("No questions are available for this assessment.");
        }

        assessmentSetup.hidden = true;
        assessmentWorkspace.hidden = false;

        displayAssessmentQuestion();

    } catch (error) {
        alert(error.message);
    } finally {
        startAssessmentButton.disabled = false;
        startAssessmentButton.textContent = "Start Assessment";
    }
}

function displayAssessmentQuestion() {
    const question = assessmentQuestions[currentAssessmentIndex];

    document.getElementById("assessmentProgress").textContent =
        `Question ${currentAssessmentIndex + 1} of ${assessmentQuestions.length}`;

    document.getElementById("assessmentType").textContent =
        question.type.toUpperCase();

    document.getElementById("assessmentQuestionTitle").textContent =
        question.title || "";

    document.getElementById("assessmentQuestion").textContent =
        question.question;

    const mcqArea = document.getElementById("assessmentMcqArea");
    const codingArea = document.getElementById("assessmentCodingArea");
    const subjectiveArea = document.getElementById("assessmentSubjectiveArea");

    mcqArea.hidden = question.type !== "mcq";
    codingArea.hidden = question.type !== "coding";
    subjectiveArea.hidden = question.type !== "subjective";

    if (question.type === "mcq") {
        displayAssessmentOptions(question);
    }

    if (question.type === "coding") {
        const savedCode =
    assessmentAnswers[question.id] || question.starter_code || "";

if (assessmentCodeMirror) {
    assessmentCodeMirror.setValue(savedCode);
} else {
    document.getElementById("assessmentCodeEditor").value = savedCode;
}

        document.getElementById("assessmentCodeOutput").textContent = "";
    }

    if (question.type === "subjective") {
        document.getElementById("assessmentWrittenAnswer").value =
            assessmentAnswers[question.id] || "";
    }

    document.getElementById("previousAssessmentButton").disabled =
        currentAssessmentIndex === 0;

    document.getElementById("nextAssessmentButton").hidden =
        currentAssessmentIndex === assessmentQuestions.length - 1;

    document.getElementById("submitAssessmentButton").hidden =
        currentAssessmentIndex !== assessmentQuestions.length - 1;
}


function displayAssessmentOptions(question) {
    const optionsContainer = document.getElementById("assessmentOptions");

    optionsContainer.innerHTML = "<legend>Select your answer</legend>";

    question.options.forEach((option, index) => {
        const label = document.createElement("label");
        const input = document.createElement("input");

        input.type = "radio";
        input.name = "assessmentAnswer";
        input.value = index;

        input.checked = assessmentAnswers[question.id] === index;

        input.addEventListener("change", () => {
            assessmentAnswers[question.id] = index;
        });

        label.appendChild(input);
        label.appendChild(document.createTextNode(" " + option));

        optionsContainer.appendChild(label);
        optionsContainer.appendChild(document.createElement("br"));
    });
}


function saveCurrentAssessmentAnswer() {
    const question = assessmentQuestions[currentAssessmentIndex];

    if (question.type === "coding") {
        assessmentAnswers[question.id] = assessmentCodeMirror
    ? assessmentCodeMirror.getValue()
    : document.getElementById("assessmentCodeEditor").value;
    }

    if (question.type === "subjective") {
        assessmentAnswers[question.id] =
            document.getElementById("assessmentWrittenAnswer").value;
    }
}

document.getElementById("nextAssessmentButton")?.addEventListener("click", () => {
    saveCurrentAssessmentAnswer();

    if (currentAssessmentIndex < assessmentQuestions.length - 1) {
        currentAssessmentIndex++;
        displayAssessmentQuestion();
    }
});

document.getElementById("previousAssessmentButton")?.addEventListener("click", () => {
    saveCurrentAssessmentAnswer();

    if (currentAssessmentIndex > 0) {
        currentAssessmentIndex--;
        displayAssessmentQuestion();
    }
});



document.getElementById("submitAssessmentButton")
    ?.addEventListener("click", submitPythonAssessment);

async function submitPythonAssessment() {
    saveCurrentAssessmentAnswer();

    const level = assessmentLevel.value;
    const submitButton = document.getElementById("submitAssessmentButton");

    submitButton.disabled = true;
    submitButton.textContent = "Marking your answers...";

    try {
        // 1. Collect MCQ answers.
        const mcqAnswers = {};

        assessmentQuestions
            .filter(question => question.type === "mcq")
            .forEach(question => {
                if (Number.isInteger(assessmentAnswers[question.id])) {
                    mcqAnswers[question.id] = assessmentAnswers[question.id];
                }
            });

        // 2. Send MCQ answers for automatic marking.
        const mcqResponse = await fetch("/api/assessments/score-mcq", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                level: level,
                answers: mcqAnswers
            })
        });

        const mcqResult = await mcqResponse.json();

        if (!mcqResponse.ok || !mcqResult.success) {
            throw new Error(mcqResult.error || "MCQ marking failed.");
        }

        // 3. Mark written answers using Gemini.
        const subjectiveQuestions = assessmentQuestions.filter(
            question => question.type === "subjective"
        );

        let subjectiveScore = 0;
        let subjectiveMaximum = 0;
        const writtenFeedback = [];

        for (const question of subjectiveQuestions) {
            const answer = assessmentAnswers[question.id] || "";
            const maximum = Number(question.max_points) || 10;  

            subjectiveMaximum += maximum;

            if (!answer.trim()) {
                writtenFeedback.push({
                    question: question.title,
                    score: 0,
                    max_points: maximum,
                    feedback: "No answer was submitted."
                });
                continue;
            }

            const response = await fetch(
                "/api/assessments/mark-subjective",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        level: level,
                        question_id: question.id,
                        answer: answer
                    })
                }
            );

            const result = await response.json();

            if (!response.ok || !result.success) {
                throw new Error(
                    result.error || "A written answer could not be marked."
                );
            }

            subjectiveScore += Number(result.score) || 0;

            writtenFeedback.push({
                question: question.title,
                score: result.score,
                max_points: result.max_points,
                feedback: result.feedback
            });
        }

        // 4. Convert written marks to the agreed 25-mark section.
        const subjectiveScaledScore = subjectiveMaximum > 0
            ? (subjectiveScore / subjectiveMaximum) * 25
            : 0;


                    // Evaluate coding answers.
        const codingQuestions = assessmentQuestions.filter(
            question => question.type === "coding"
        );

        let codingRawScore = 0;

        for (const question of codingQuestions) {
            const learnerCode = assessmentAnswers[question.id] || "";

            const result = await evaluateCodingQuestion(
                question,
                learnerCode
            );

            codingRawScore += result.score;

            console.log(
                "Coding result:",
                question.title,
                result
            );
        }

        // Scale coding marks to 45.
        const codingMaximum = codingQuestions.length * 3;

        const codingScaledScore = codingMaximum > 0
            ? (codingRawScore / codingMaximum) * 45
            : 0;

        const totalScore =
            Number(mcqResult.score) +
            codingScaledScore +
            subjectiveScaledScore;


        // 5. Display provisional results.
        alert(
    "PYTHON INTERNSHIP ASSESSMENT RESULTS\n\n" +
    "MCQ SCORE: " + mcqResult.score + " / 30\n" +
    "CODING SCORE: " + codingScaledScore.toFixed(2) + " / 45\n" +
    "WRITTEN SCORE: " + subjectiveScaledScore.toFixed(2) + " / 25\n\n" +
    "TOTAL SCORE: " + totalScore.toFixed(2) + " / 100"
);

        console.log("Written answer feedback:", writtenFeedback);

    } catch (error) {
        console.error("Assessment submission error:", error);
        alert("Assessment marking failed: " + error.message);

    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Submit Assessment";
    }
}




// ==========================================
// PYTHON ASSESSMENT CODE EXECUTION
// ==========================================

let assessmentPyodide = null;

async function getAssessmentPyodide() {
    if (!assessmentPyodide) {
        assessmentPyodide = await loadPyodide();
    }

    return assessmentPyodide;
}

async function runAssessmentPythonCode() {
    const editor = document.getElementById("assessmentCodeEditor");
    const output = document.getElementById("assessmentCodeOutput");
    const runButton = document.getElementById("runAssessmentCodeButton");

    const code = assessmentCodeMirror
    ? assessmentCodeMirror.getValue()
    : editor.value;

    if (!code.trim()) {
        output.textContent = "Please write your Python code first.";
        return;
    }

    runButton.disabled = true;
    runButton.textContent = "Running...";

    try {
        const pyodide = await getAssessmentPyodide();

        await pyodide.runPythonAsync(`
import sys
from io import StringIO

_output = StringIO()
sys.stdout = _output
sys.stderr = _output
`);

        await pyodide.runPythonAsync(code);

        const result = await pyodide.runPythonAsync(
            "_output.getvalue()"
        );

        output.textContent = result || "Code executed successfully. No output was produced.";

    } catch (error) {
        output.textContent = "Python error:\n" + error.message;

    } finally {
        runButton.disabled = false;
        runButton.textContent = "Run Code";
    }
}

document.getElementById("runAssessmentCodeButton")
    ?.addEventListener("click", runAssessmentPythonCode);

    
// ==========================================
// CODEMIRROR PYTHON EDITOR
// ==========================================

let assessmentCodeMirror = null;

function initializeAssessmentCodeEditor() {
    const textarea = document.getElementById("assessmentCodeEditor");

    if (!textarea || !window.CodeMirror || assessmentCodeMirror) {
        return;
    }

    assessmentCodeMirror = CodeMirror.fromTextArea(textarea, {
        mode: "python",
        theme: "material-darker",
        lineNumbers: true,
        indentUnit: 4,
        tabSize: 4,
        indentWithTabs: false,
        lineWrapping: true,
        matchBrackets: true,
        autofocus: false
    });

    assessmentCodeMirror.setSize("100%", 320);
}

// Initialize the editor when the page loads.
initializeAssessmentCodeEditor();


// ==========================================
// SUBMIT PYTHON INTERNSHIP ASSESSMENT
// ==========================================

document.getElementById("submitAssessmentButton")
    ?.addEventListener("click", submitPythonAssessment);

async function submitPythonAssessment() {
    saveCurrentAssessmentAnswer();

    const level = assessmentLevel.value;
    const submitButton = document.getElementById("submitAssessmentButton");

    submitButton.disabled = true;
    submitButton.textContent = "Marking your answers...";

    try {
        // Mark multiple-choice answers.
        const mcqAnswers = {};

        assessmentQuestions
            .filter(question => question.type === "mcq")
            .forEach(question => {
                if (Number.isInteger(assessmentAnswers[question.id])) {
                    mcqAnswers[question.id] = assessmentAnswers[question.id];
                }
            });

        const mcqResponse = await fetch("/api/assessments/score-mcq", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                level: level,
                answers: mcqAnswers
            })
        });

        const mcqResult = await mcqResponse.json();

        if (!mcqResponse.ok || !mcqResult.success) {
            throw new Error(mcqResult.error || "MCQ marking failed.");
        }

        // Mark written answers using Gemini.
        const subjectiveQuestions = assessmentQuestions.filter(
            question => question.type === "subjective"
        );

        let subjectiveScore = 0;
        let subjectiveMaximum = 0;

        for (const question of subjectiveQuestions) {
            const answer = assessmentAnswers[question.id] || "";
            const maximum = Number(question.max_points) || 10;

            subjectiveMaximum += maximum;

            if (!answer.trim()) continue;

            const response = await fetch(
                "/api/assessments/mark-subjective",
                {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({
                        level: level,
                        question_id: question.id,
                        answer: answer
                    })
                }
            );

            const result = await response.json();

            if (!response.ok || !result.success) {
                throw new Error(
                    result.error || "Written-answer marking failed."
                );
            }

            subjectiveScore += Number(result.score) || 0;
        }

        const subjectiveScaledScore = subjectiveMaximum > 0
            ? (subjectiveScore / subjectiveMaximum) * 25
            : 0;

        alert(
            "MCQ SCORE: " + mcqResult.score + " / 30\n" +
            "WRITTEN SCORE: " +
            subjectiveScaledScore.toFixed(2) + " / 25\n\n" +
            "Coding evaluation and final score are not connected yet."
        );

    } catch (error) {
        console.error("Assessment submission error:", error);
        alert("Assessment marking failed: " + error.message);

    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Submit Assessment";
    }
}



// ==========================================
// PYTHON CODING ANSWER EVALUATION
// ==========================================

async function evaluateCodingQuestion(question, learnerCode) {
    const pyodide = await getAssessmentPyodide();

    if (!learnerCode.trim()) {
        return {
            passed: 0,
            total: question.test_cases.length,
            score: 0,
            max_points: 3,
            results: []
        };
    }

    // Identify the function name from the starter code.
    const functionMatch = question.starter_code.match(
        /def\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(/
    );

    if (!functionMatch) {
        throw new Error("Could not identify the expected Python function.");
    }

    const functionName = functionMatch[1];

    try {
        await pyodide.runPythonAsync(learnerCode);

        const learnerFunction = pyodide.globals.get(functionName);

        if (typeof learnerFunction !== "function") {
            throw new Error("Your code must define " + functionName + "().");
        }

        let passed = 0;
        const results = [];

        for (const testCase of question.test_cases) {
            let actual;
            let actualProxy;

            try {
                const argsProxy = pyodide.toPy(testCase.input);

                try {
                    actualProxy = learnerFunction(...argsProxy);
                    actual = actualProxy?.toJs
                        ? actualProxy.toJs({ dict_converter: Object.fromEntries })
                        : actualProxy;
                } finally {
                    argsProxy.destroy();
                }

                const expected = testCase.expected;

                const normalise = value => {
                    if (Array.isArray(value)) {
                        return value.map(normalise);
                    }

                    if (value && typeof value === "object") {
                        return Object.fromEntries(
                            Object.entries(value).map(
                                ([key, item]) => [key, normalise(item)]
                            )
                        );
                    }

                    return value;
                };

                const isCorrect =
                    JSON.stringify(normalise(actual)) ===
                    JSON.stringify(normalise(expected));

                if (isCorrect) passed++;

                results.push({
                    passed: isCorrect,
                    expected: expected,
                    actual: actual
                });

            } catch (error) {
                results.push({
                    passed: false,
                    expected: testCase.expected,
                    error: error.message
                });
            } finally {
                if (actualProxy && actualProxy.destroy) {
                    actualProxy.destroy();
                }
            }
        }

        learnerFunction.destroy();

        return {
            passed: passed,
            total: question.test_cases.length,
            score: question.test_cases.length > 0
                ? (passed / question.test_cases.length) * 3
                : 0,
            max_points: 3,
            results: results
        };

    } catch (error) {
        return {
            passed: 0,
            total: question.test_cases.length,
            score: 0,
            max_points: 3,
            error: error.message,
            results: []
        };
    }
}
