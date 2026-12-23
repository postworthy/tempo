export function validateScenarioSchema(document: unknown): string[];
export function runEvaluations(root?: string): {
  passed: boolean;
  failures: string[];
  fixture_count: number;
  authority_cases: number;
  agent_trials_run: number;
};
export function gradeTrial(
  item: { id: string; expected_skill: string | null; checks: string[] },
  trial: unknown,
): {
  sample: string;
  scenario: string;
  routing_matches: boolean;
  meets_rubric: boolean;
  missed: string[];
};
