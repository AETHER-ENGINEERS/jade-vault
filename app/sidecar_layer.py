# ---------- the sidecar: Jade's tool for a jade-py server (Pandora Dee Fae's design, shared with Jade, 2026-12-15) ----------
# Exec'd by build.py near the end, before the People layer (so its words read as names there too). modules/sidecar.js holds the feature; these are the places the page
# has to know about it: the module itself, its tool switch and case, its settings, and its token as a secret.

rep("/* =====================================================================\n   BOOT",
    rd('sidecar.js') + "\n/* =====================================================================\n   BOOT")
rep("t.name === 'onnx' || t.name === 'browser')", "t.name === 'onnx' || t.name === 'browser' || t.name === 'sidecar')")
rep("(t.name !== 'backup' || S.abOn)", "(t.name !== 'backup' || S.abOn) && (t.name !== 'sidecar' || sidecarOn())")
rep("    case 'backup': return await backupTool(args);\n",
    "    case 'backup': return await backupTool(args);\n    case 'sidecar': return await sidecarTool(args);\n")
rep("abOn: false, ", "abOn: false, sidecarEnabled: false, sidecarUrl: '', sidecarToken: '', ")
rep("'abToken', 'abPass', 'seasidePair']", "'abToken', 'abPass', 'seasidePair', 'sidecarToken']")
rep("""          <div class="hint mt-1" id="abStatus"></div>
        </div>
      </section>
""", """          <div class="hint mt-1" id="abStatus"></div>
        </div>
      </section>

      <section data-tab="app" class="flex flex-col gap-3">
        <div class="pane-h">Sidecar</div>
        <p class="text-sm leading-relaxed text-[#c2d6ce]">A <b>sidecar</b> is a jade-py server (<span class="text-yl">jade serve</span>) on a computer you choose. Jade reaches it with her <span class="text-yl">sidecar</span> tool: its own vault on that disk, its own tools, and turns of its own with its model. Put the same token here and in the sidecar's <span class="text-yl">api_token</span>.</p>
        <label class="flex items-center gap-2 text-sm" for="sSidecarOn"><input type="checkbox" id="sSidecarOn" class="accent-emerald-400 w-4 h-4"> <b>Use a sidecar</b></label>
        <div class="grid grid-cols-2 gap-2">
          <div class="col-span-2"><label class="lbl" for="sSidecarUrl">Sidecar address</label><input id="sSidecarUrl" class="field mt-1" placeholder="http://192.168.1.20:8760" autocomplete="off"></div>
          <div class="col-span-2"><label class="lbl" for="sSidecarToken">Token</label><input id="sSidecarToken" type="password" class="field mt-1" autocomplete="off"></div>
        </div>
        <div class="flex flex-wrap items-center gap-2"><button type="button" id="btnSidecarTest" class="btn btn-solid cut cut-sm">Test</button><button type="button" id="btnSidecarToken" class="btn btn-ghost">New token</button><button type="button" id="btnSidecarCopy" class="btn btn-ghost">Copy token</button></div>
        <div class="hint" id="sidecarStatus"></div>
        <div class="hint">In the Android app any address works. In a browser tab the sidecar has to allow this page (CORS).</div>
      </section>
""")
