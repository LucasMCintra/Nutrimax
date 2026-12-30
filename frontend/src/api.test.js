import { getBrowserApiUrl } from "./api";

describe("getBrowserApiUrl", () => {
  it("uses the local backend during development", () => {
    expect(getBrowserApiUrl({ protocol: "http:", hostname: "localhost" })).toBe("http://localhost:8000/api/v1");
  });

  it("uses the same-origin rewrite when deployed", () => {
    expect(getBrowserApiUrl({ protocol: "https:", hostname: "app.example.com" })).toBe("/api/v1");
  });
});
