// 1. Custom CSS Selector
const extractorSelect = document.getElementById("extractor");
const selectorGroup = document.getElementById("selector-group");
const selectorInput = document.getElementById("selector");
if (extractorSelect && selectorGroup && selectorInput) {
  extractorSelect.addEventListener("change", function () {
    const isCustom = this.value === "custom";
    selectorGroup.hidden = !isCustom;
    selectorInput.required = isCustom;
    if (!isCustom) {
      selectorInput.value = "";
    }
  });
}

// 2. Search Extracted Results
const resultSearch = document.getElementById("resultSearch");
const resultCards = document.querySelectorAll(".searchable-item");
const searchCount = document.getElementById("search-count");
const noSearchResults = document.getElementById("no-search-results");
if (resultSearch) {
  resultSearch.addEventListener("input", function () {
    const searchText = this.value.toLowerCase().trim();
    let visibleCount = 0;
    resultCards.forEach(function (card) {
      const cardText = card.textContent.toLowerCase();
      const isVisible = cardText.includes(searchText);
      card.style.display = isVisible ? "" : "none";
      if (isVisible) {
        visibleCount++;
      }
    });
    if (searchCount) {
      searchCount.textContent = `Showing ${visibleCount} of ${resultCards.length} results`;
    }
    if (noSearchResults) {
      noSearchResults.hidden = visibleCount !== 0;
    }
  });
}

// 3. Export Extracted Data
const exportData = window.cognifyz_EXPORT_DATA;
function downloadFile(content, filename, fileType) {
  const blob = new Blob([content], {
    type: fileType,
  });
  const fileURL = URL.createObjectURL(blob);
  const downloadLink = document.createElement("a");
  downloadLink.href = fileURL;
  downloadLink.download = filename;
  document.body.appendChild(downloadLink);
  downloadLink.click();
  document.body.removeChild(downloadLink);
  setTimeout(function () {
    URL.revokeObjectURL(fileURL);
  }, 1000);
}
function hasExportData() {
  return Array.isArray(exportData) && exportData.length > 0;
}

// 4. Export Data as JSON
const exportJSON = document.getElementById("exportJSON");
if (exportJSON) {
  exportJSON.addEventListener("click", function () {
    if (!hasExportData()) {
      alert("No data available to export.");
      return;
    }
    const jsonData = JSON.stringify(exportData, null, 4);
    downloadFile(jsonData, "cognifyz-data.json", "application/json");
  });
}

// 5. Export Data as CSV
const exportCSV = document.getElementById("exportCSV");
if (exportCSV) {
  exportCSV.addEventListener("click", function () {
    if (!hasExportData()) {
      alert("No data available to export.");
      return;
    }
    const headers = [
      ...new Set(
        exportData.flatMap(function (item) {
          return Object.keys(item);
        }),
      ),
    ];
    const rows = [headers];
    exportData.forEach(function (item) {
      const row = headers.map(function (header) {
        const value = item[header];
        if (value === undefined || value === null) {
          return "";
        }
        if (typeof value === "object") {
          return JSON.stringify(value);
        }
        return String(value);
      });
      rows.push(row);
    });
    const csvContent = rows
      .map(function (row) {
        return row
          .map(function (value) {
            return `"${String(value).replace(/"/g, '""')}"`;
          })
          .join(",");
      })
      .join("\n");
    downloadFile(
      "\uFEFF" + csvContent,
      "cognifyz-data.csv",
      "text/csv;charset=utf-8;",
    );
  });
}
2;
