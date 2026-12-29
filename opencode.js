import { join } from "node:path"

async function readSkill(path) {
  const text = await Bun.file(path).text()
  const header = /^---\r?\n(.*?)\r?\n---(?:\r?\n|$)/s.exec(text)
  if (!header) throw new Error(`Missing frontmatter in ${path}`)

  const fields = Bun.YAML.parse(header[1])
  const { name, description } = fields
  const skill = { id: name, name, description, path, content: text.slice(header[0].length) }
  if (fields["disable-model-invocation"]) skill.autoinvoke = false
  return skill
}

export default {
  id: "vivshaw.skills",
  async setup(ctx) {
    const cwd = join(import.meta.dir, "skills")
    const paths = new Bun.Glob("*/SKILL.md").scanSync({ cwd, absolute: true })
    const skills = await Promise.all(Array.from(paths, readSkill))

    await ctx.skill.transform((editor) => {
      for (const skill of skills) {
        if (!editor.get(skill.id)) editor.add(skill)
      }
    })
  },
}
