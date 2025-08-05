import { Hono } from "hono";
import { uscToLevelData } from "sonolus-pjsekai-engine-extended";
import { anyToUSC } from "sonolus-pjsekai-engine-extended";

export const app = new Hono();

app.get("/", (c) => {
  return c.text("Hello Hono!");
});

app.post("/convert", async (c) => {
  const anyData = await c.req.arrayBuffer();

  const { format, usc } = anyToUSC(new Uint8Array(anyData));
  console.log(`Converted ${format} chart data to USC chart data`);

  const chartJson = uscToLevelData(usc);
  return c.json(JSON.stringify(chartJson), 200);
});
