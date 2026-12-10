// Live order summary for the menu page.
// The form still works without JavaScript; this only improves the experience.
(function () {
  "use strict";

  var MAX_QTY = 20;
  var taxRate = window.TAX_RATE || 0;
  var money = new Intl.NumberFormat("en-IE", { style: "currency", currency: "EUR" });

  var form = document.getElementById("order-form");
  if (!form) { return; }

  var dishes = Array.prototype.slice.call(form.querySelectorAll(".dish:not(.is-soldout)"));
  var list = document.getElementById("summary-items");
  var empty = document.getElementById("summary-empty");
  var submit = document.getElementById("submit-btn");
  var mobileBar = document.getElementById("mobile-bar");

  function clamp(value) {
    var n = parseInt(value, 10);
    if (isNaN(n) || n < 0) { return 0; }
    return Math.min(n, MAX_QTY);
  }

  function update() {
    var subtotal = 0;
    var count = 0;
    list.innerHTML = "";

    dishes.forEach(function (dish) {
      var input = dish.querySelector("input");
      var qty = clamp(input.value);
      var price = parseFloat(dish.dataset.price);
      dish.classList.toggle("is-selected", qty > 0);
      if (qty === 0) { return; }

      subtotal += qty * price;
      count += qty;
      var li = document.createElement("li");
      var label = document.createElement("span");
      var qtySpan = document.createElement("span");
      qtySpan.className = "qty";
      qtySpan.textContent = qty + "×";
      label.appendChild(qtySpan);
      label.appendChild(document.createTextNode(dish.dataset.name));
      var amount = document.createElement("span");
      amount.textContent = money.format(qty * price);
      li.appendChild(label);
      li.appendChild(amount);
      list.appendChild(li);
    });

    var tax = Math.round(subtotal * taxRate * 100) / 100;
    var total = subtotal + tax;
    document.getElementById("t-subtotal").textContent = money.format(subtotal);
    document.getElementById("t-tax").textContent = money.format(tax);
    document.getElementById("t-total").textContent = money.format(total);
    document.getElementById("mb-count").textContent = count;
    document.getElementById("mb-total").textContent = money.format(total);

    empty.hidden = count > 0;
    submit.disabled = count === 0;
    submit.textContent = count > 0 ? "Place order · " + money.format(total) : "Place order";
    mobileBar.classList.toggle("is-visible", count > 0);
  }

  // + / − buttons
  form.addEventListener("click", function (event) {
    var button = event.target.closest(".step");
    if (!button) { return; }
    var input = button.parentElement.querySelector("input");
    input.value = clamp(clamp(input.value) + parseInt(button.dataset.step, 10));
    update();
  });

  // Typing directly into a quantity box
  form.addEventListener("input", function (event) {
    if (event.target.matches(".stepper input")) { update(); }
  });
  form.addEventListener("change", function (event) {
    if (event.target.matches(".stepper input")) {
      event.target.value = clamp(event.target.value);
      update();
    }
  });

  update();
}());
