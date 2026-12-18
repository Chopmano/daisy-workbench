/**
 * Daisy Local Web Studio — UI Core Helpers (templates/ui_core.js)
 * รวม helper กลางสำหรับ Pagination (100/page), Empty State, Toast, Debounce และ Keyboard Shortcuts
 * ใช้ได้ทันทีแบบ Zero-Build (Vanilla JS) โดยไม่ต้องพึ่ง bundler
 */

(function (global) {
  "use strict";

  const DEFAULT_PAGE_SIZE = 100;

  // [BASELINE] แปลงอักขระพิเศษก่อนแทรกใน HTML ป้องกัน XSS และ attribute เพี้ยน
  function escapeHtml(val) {
    return String(val ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  // ดึง SVG icon จาก window.Icons ถ้ามี หรือใช้ fallback SVG แบบ 1.75px stroke
  function getIcon(name, sizeClass = "w-4 h-4") {
    if (global.Icons && typeof global.Icons.get === "function") {
      return global.Icons.get(name, sizeClass);
    }
    const cls = escapeHtml(sizeClass);
    const paths = {
      chevronLeft: '<polyline points="15 18 9 12 15 6"></polyline>',
      chevronRight: '<polyline points="9 18 15 12 9 6"></polyline>',
      chevronsLeft: '<polyline points="11 17 6 12 11 7"></polyline><polyline points="18 17 13 12 18 7"></polyline>',
      chevronsRight: '<polyline points="13 17 18 12 13 7"></polyline><polyline points="6 17 11 12 6 7"></polyline>',
      search: '<circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line>',
      check: '<polyline points="20 6 9 17 4 12"></polyline>',
      alert: '<circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line>',
      info: '<circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line>',
    };
    const body = paths[name] || paths.info;
    return `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${body}</svg>`;
  }

  /**
   * หน่วงเวลาการเรียกฟังก์ชัน (ใช้กับ Search Input เพื่อลดการ render/fetch ถี่เกินไป)
   */
  function debounce(fn, waitMs = 180) {
    let timer = null;
    return function (...args) {
      clearTimeout(timer);
      timer = setTimeout(() => fn.apply(this, args), waitMs);
    };
  }

  /**
   * เรนเดอร์แถบ Pagination มาตรฐาน (ค่าเริ่มต้น 100 / page)
   * รองรับทั้ง container เดียว หรือส่ง Array ของ container (บน+ล่าง) พร้อมกัน
   */
  function renderPagination(targets, opts = {}) {
    const list = Array.isArray(targets) ? targets : [targets];
    const pageSize = Math.max(1, Number(opts.pageSize) || DEFAULT_PAGE_SIZE);
    const totalItems = Math.max(0, Number(opts.totalItems) || 0);
    const totalPages = Math.max(1, Math.ceil(totalItems / pageSize));
    const curPage = Math.min(Math.max(1, Number(opts.page) || 1), totalPages);
    const sizeOptions = Array.isArray(opts.pageSizeOptions) && opts.pageSizeOptions.length
      ? opts.pageSizeOptions
      : [100, 200];

    const fromIdx = totalItems === 0 ? 0 : (curPage - 1) * pageSize + 1;
    const toIdx = Math.min(totalItems, curPage * pageSize);

    const sizeSelectHtml = typeof opts.onPageSizeChange === "function"
      ? `<select data-uicore-pagesize class="px-2 py-1 rounded-lg border border-slate-200 bg-white text-xs font-mono text-slate-700 focus:outline-none">
          ${sizeOptions.map((n) => `<option value="${n}" ${Number(n) === pageSize ? "selected" : ""}>${n} / page</option>`).join("")}
        </select>`
      : "";

    const html = totalItems === 0
      ? ""
      : `<div class="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-600">
          <div class="font-mono text-[11px] text-slate-500">
            Showing <strong class="text-slate-800">${fromIdx}–${toIdx}</strong> of <strong class="text-slate-800">${totalItems}</strong>
          </div>
          <div class="flex items-center gap-1.5">
            ${sizeSelectHtml}
            <button type="button" data-uicore-page="1" ${curPage <= 1 ? "disabled" : ""} title="First Page"
              class="p-1.5 rounded-lg border border-slate-200 bg-white ${curPage <= 1 ? "opacity-40 cursor-not-allowed" : "hover:bg-slate-100 cursor-pointer"}">
              ${getIcon("chevronsLeft", "w-3.5 h-3.5")}
            </button>
            <button type="button" data-uicore-page="${curPage - 1}" ${curPage <= 1 ? "disabled" : ""} title="Previous Page"
              class="p-1.5 rounded-lg border border-slate-200 bg-white ${curPage <= 1 ? "opacity-40 cursor-not-allowed" : "hover:bg-slate-100 cursor-pointer"}">
              ${getIcon("chevronLeft", "w-3.5 h-3.5")}
            </button>
            <span class="px-2 font-mono text-slate-700">Page <strong>${curPage}</strong> / ${totalPages}</span>
            <button type="button" data-uicore-page="${curPage + 1}" ${curPage >= totalPages ? "disabled" : ""} title="Next Page"
              class="p-1.5 rounded-lg border border-slate-200 bg-white ${curPage >= totalPages ? "opacity-40 cursor-not-allowed" : "hover:bg-slate-100 cursor-pointer"}">
              ${getIcon("chevronRight", "w-3.5 h-3.5")}
            </button>
            <button type="button" data-uicore-page="${totalPages}" ${curPage >= totalPages ? "disabled" : ""} title="Last Page"
              class="p-1.5 rounded-lg border border-slate-200 bg-white ${curPage >= totalPages ? "opacity-40 cursor-not-allowed" : "hover:bg-slate-100 cursor-pointer"}">
              ${getIcon("chevronsRight", "w-3.5 h-3.5")}
            </button>
          </div>
        </div>`;

    for (const el of list) {
      if (!el) continue;
      el.innerHTML = html;
      if (!html) continue;

      el.querySelectorAll("[data-uicore-page]").forEach((btn) => {
        btn.addEventListener("click", () => {
          if (btn.disabled) return;
          const next = Number(btn.getAttribute("data-uicore-page"));
          if (typeof opts.onPageChange === "function" && next >= 1 && next <= totalPages) {
            opts.onPageChange(next);
          }
        });
      });

      const sel = el.querySelector("[data-uicore-pagesize]");
      if (sel && typeof opts.onPageSizeChange === "function") {
        sel.addEventListener("change", () => {
          const nextSize = Number(sel.value) || DEFAULT_PAGE_SIZE;
          opts.onPageSizeChange(nextSize);
        });
      }
    }
  }

  /**
   * เรนเดอร์หน้า Empty State มาตรฐาน (แยกกรณีคลังว่าง vs Filter แล้วไม่พบข้อมูล)
   */
  function renderEmptyState(el, opts = {}) {
    if (!el) return;
    const isFiltered = Boolean(opts.isFiltered);
    const title = opts.title || (isFiltered ? "No matching items" : "No items yet");
    const subtitle = opts.subtitle || (isFiltered
      ? "Try adjusting your search query or active filters."
      : "Add your first item or run a scan to populate this library.");

    el.innerHTML = `
      <div class="flex flex-col items-center justify-center py-12 px-4 text-center rounded-2xl border border-dashed border-slate-200 bg-white/70">
        <div class="w-10 h-10 rounded-full bg-slate-100 text-slate-500 flex items-center justify-center mb-3">
          ${getIcon("search", "w-5 h-5")}
        </div>
        <h3 class="text-sm font-semibold text-slate-800">${escapeHtml(title)}</h3>
        <p class="text-xs text-slate-500 mt-1 max-w-sm">${escapeHtml(subtitle)}</p>
        ${isFiltered && typeof opts.onReset === "function"
          ? `<button type="button" data-uicore-reset class="mt-4 px-3 py-1.5 rounded-lg bg-indigo-600 text-white text-xs font-medium hover:bg-indigo-700 cursor-pointer">Reset Filters</button>`
          : ""}
      </div>
    `;

    const resetBtn = el.querySelector("[data-uicore-reset]");
    if (resetBtn && typeof opts.onReset === "function") {
      resetBtn.addEventListener("click", opts.onReset);
    }
  }

  /**
   * แสดง Toast แจ้งเตือนแบบไม่บล็อกหน้าจอ (มุมขวาล่าง)
   */
  function showToast(message, type = "info", durationMs = 2800) {
    let container = document.getElementById("toast-container");
    if (!container) {
      container = document.createElement("div");
      container.id = "toast-container";
      container.className = "fixed bottom-12 right-4 z-50 flex flex-col gap-2 max-w-sm";
      document.body.appendChild(container);
    }

    const tone = {
      success: "border-emerald-200 bg-emerald-50 text-emerald-800",
      error: "border-rose-200 bg-rose-50 text-rose-800",
      info: "border-slate-200 bg-white text-slate-800",
    }[type] || "border-slate-200 bg-white text-slate-800";

    const iconName = type === "success" ? "check" : (type === "error" ? "alert" : "info");
    const toast = document.createElement("div");
    toast.className = `flex items-center gap-2 px-3 py-2 rounded-xl border shadow-sm text-xs font-medium ${tone}`;
    toast.innerHTML = `${getIcon(iconName, "w-4 h-4 shrink-0")}<span>${escapeHtml(message)}</span>`;
    container.appendChild(toast);

    setTimeout(() => {
      toast.remove();
    }, durationMs);
  }

  /**
   * ผูก Keyboard Shortcuts มาตรฐาน: Escape (ปิด Modal/Drawer) และ '/' (โฟกัส Search)
   */
  function bindGlobalShortcuts({ onEscape, searchInput } = {}) {
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && typeof onEscape === "function") {
        onEscape(e);
        return;
      }

      const tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : "";
      const isTyping = tag === "input" || tag === "textarea" || tag === "select" || e.target?.isContentEditable;
      if (e.key === "/" && !isTyping && searchInput) {
        const inputEl = typeof searchInput === "string" ? document.querySelector(searchInput) : searchInput;
        if (inputEl) {
          e.preventDefault();
          inputEl.focus();
          inputEl.select?.();
        }
      }
    });
  }

  global.UICore = {
    DEFAULT_PAGE_SIZE,
    escapeHtml,
    debounce,
    renderPagination,
    renderEmptyState,
    showToast,
    bindGlobalShortcuts,
  };
})(window);
