import { asset } from '$app/paths';

/** URL of a published lesson file. Paths are only known at run time, hence the cast. */
export const fileUrl = (path: string) => asset(path as Parameters<typeof asset>[0]);
