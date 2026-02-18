console.log("NEW UI LOADED V2");
let notes = [];
let selectedText = "";
let generatedOutput = "";




chrome.storage.local.get(["generatedOutput"], (result) => {
    generatedOutput = result.generatedOutput || "";
});


chrome.storage.local.get(["notes"], (result) => {
    notes = result.notes || [];
    document.getElementById("noteCount").innerText = "Notes: " + notes.length;
});


const responseDiv = document.getElementById("response");
const addNoteBtn = document.getElementById("addNoteBtn");

document.getElementById("askBtn").addEventListener("click", async () => {

    const query = document.getElementById("question").value;

    if (!query.trim()) {
        showToast("Enter a question ❌");
        return;
    }
    const res = await fetch("http://127.0.0.1:8000/query", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ query })
    });

    if (!res.ok) {
        const text = await res.text();
        console.error("Query Error:", text);
        showToast("Query failed ❌");
        return;
    }

    const data = await res.json();

    document.getElementById("response").innerText =
        data.answer || JSON.stringify(data, null, 2);

    // ✅ clear old notes
    document.getElementById("notesOutput").innerText = "";
});





document.getElementById("ingestBtn").addEventListener("click", async () => {

    // Step 1: Get current tab
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

    // Step 2: Extract page text
    const result = await chrome.scripting.executeScript({
        target: { tabId: tab.id },
        func: () => document.body.innerText
    });

    const pageText = result[0].result;

    // Step 3: Send to backend
    await fetch("http://127.0.0.1:8000/ingest", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            tabs: [
                {
                    text: pageText,
                    url: tab.url
                }
            ]
        })
    });

    showToast("Page ingested 🚀");
});



responseDiv.addEventListener("mouseup", (e) => {

    const selection = window.getSelection().toString();

    if (selection.length > 0) {
        selectedText = selection;

        addNoteBtn.style.display = "block";
        addNoteBtn.style.top = e.clientY + "px";
        addNoteBtn.style.left = e.clientX + "px";

    } else {
        addNoteBtn.style.display = "none";
    }
});



addNoteBtn.addEventListener("click", () => {

    if (selectedText) {
        notes.push({
            text: selectedText,
            label: "Important"
        });

        chrome.storage.local.set({ notes });

        console.log("Saved Notes:", notes);

        document.getElementById("noteCount").innerText = "Notes: " + notes.length;

        addNoteBtn.style.display = "none";
        window.getSelection().removeAllRanges();

        showToast("Added to notes ✅");
    }
});


function showToast(message) {
    const toast = document.getElementById("toast");

    toast.innerText = message;
    toast.style.display = "block";

    setTimeout(() => {
        toast.style.display = "none";
    }, 1500);
}



document.getElementById("generateBtn").addEventListener("click", async () => {

    if (notes.length === 0) {
        showToast("No notes selected ❌");
        return;
    }

    const res = await fetch("http://127.0.0.1:8000/generate-notes", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            notes: notes,
            include_summary: true,
            include_keypoints: true,
            include_qa: true
        })
    });

    if (!res.ok) {
        const text = await res.text();
        console.error("Generate Notes Error:", text);
        showToast("Notes failed ❌");
        return;
    }

    const data = await res.json();
    generatedOutput = data.output;
    chrome.storage.local.set({ generatedOutput });


    // Show result in response box
    document.getElementById("notesOutput").innerText = data.output;
    notes = [];
    chrome.storage.local.set({ notes });
    document.getElementById("noteCount").innerText = "Notes: 0";

});


document.getElementById("pdfBtn").addEventListener("click", async () => {

    if (!generatedOutput) {
        showToast("Generate notes first ❌");
        return;
    }

    const res = await fetch("http://127.0.0.1:8000/generate-pdf", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            notes: [{ text: generatedOutput, label: "Generated" }],
            include_summary: true,
            include_keypoints: true,
            include_qa: true
        })
    });

    if (!res.ok) {
        const text = await res.text();
        console.error(text);
        showToast("PDF failed ❌");
        return;
    }

    const blob = await res.blob();

    const url = window.URL.createObjectURL(blob);

    const a = document.createElement("a");
    a.href = url;
    a.download = "Cortexa_Notes.pdf";
    a.click();

    showToast("PDF downloaded 📄");

    generatedOutput = "";
    chrome.storage.local.remove("generatedOutput");
});

