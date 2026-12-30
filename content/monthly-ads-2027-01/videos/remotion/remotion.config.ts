import {Config} from '@remotion/cli/config';
import fs from 'node:fs';

// This sandbox blocks the browser download hosts, so point Remotion at the Chrome Headless Shell
// copied from Microsoft's Playwright image (see ../../design/_render/setup.sh).
// On a normal machine leave REMOTION_CHROME unset and delete nothing: Remotion downloads its own.
const local =
  process.env.REMOTION_CHROME ??
  '/home/user/thirdparty/ms-playwright/chromium_headless_shell-1260/chrome-headless-shell-linux64/chrome-headless-shell';
if (fs.existsSync(local)) {
  Config.setBrowserExecutable(local);
}
Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(92);
Config.setCodec('h264');
Config.setPixelFormat('yuv420p');
Config.setOverwriteOutput(true);
