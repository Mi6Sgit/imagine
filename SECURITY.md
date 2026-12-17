# Security

## Working with media

Use files you created or trust and a maintained FFmpeg build. Run the helper as an ordinary user in a separate project folder. Its checks cover file naming, duplicate content, decoding and selected frames. They do not establish whether a file is safe.

Keep sensitive project notes, real customer data, keys and generated project folders out of public issues and pull requests. Review what your agent can share with media services before starting a run.

## Reporting a vulnerability

Use **Security → Report a vulnerability** on GitHub when available. Otherwise open an issue asking for a private security contact. Leave out sensitive details until you have a private channel.

In private, include the affected revision, Python and FFmpeg versions, the impact and a minimal reproduction using synthetic data.
