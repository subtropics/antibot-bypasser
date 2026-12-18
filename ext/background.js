browser.runtime.onMessage.addListener((msg, sender, sendResp) => {
  fetch("http://localhost:8020/ret", {
    method: "POST",
    headers: { "Content-Type": "text/html" },
    body: msg.body
  })
  setTimeout(() => {
    if (!sender.tab.pinned) { // refuse to prune our blank
      browser.tabs.remove(sender.tab.id)
    }
  }, 200)
})
browser.tabs.query({ active: true }).then((ctab)=>{
  browser.tabs.update(ctab.id,{"pinned":true})
})
browser.tabs.query({"active": false}).then((tabs)=>{ // prune all inactive tabs
    tabs.forEach(tab => {
      browser.tabs.remove(tab.id)
    });
})
browser.tabs.query({"lastFocusedWindow": false}).then((tabs)=>{ // prune any active tabs in backgroun window if browser decides it wants to restore them idk
    tabs.forEach(tab => {
      browser.tabs.remove(tab.id)
    });
})
