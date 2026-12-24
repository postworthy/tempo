type Observation = [label: string, seconds: number, omissions: string, veto: string];

export function compare(packet: {
  key: string;
  release: Observation[];
  candidate: Observation[];
}): {
  key: string;
  releaseMisses: number;
  candidateMisses: number;
  gains: string[][];
  regressions: string[];
  flags: string[];
  clearsReviewThreshold: boolean;
};
