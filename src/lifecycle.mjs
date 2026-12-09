import {transactionsStatusNumberToName, executionResultNumberToName} from 'genlayer-js/types';
export function classify(tx) {
  const status = String(tx.statusName ?? transactionsStatusNumberToName[String(tx.status)] ?? tx.status ?? '').toUpperCase();
  const result = String(tx.txExecutionResultName ?? tx.execution_result ?? tx.tx_execution_result ?? executionResultNumberToName[String(tx.txExecutionResult)] ?? '').toUpperCase();
  if (['CANCELED','CANCELLED','UNDETERMINED','LEADER_TIMEOUT','VALIDATORS_TIMEOUT'].includes(status)) return 'failed';
  if (['ACCEPTED','FINALIZED'].includes(status)) return result === 'FINISHED_WITH_RETURN' ? (status === 'FINALIZED' ? 'successful' : 'accepted') : 'failed';
  return 'pending';
}
export function pinned(url) {
  const parts = url.split('/');
  return parts.length >= 7 && parts[0] === 'https:' && parts[1] === '' && parts[2] === 'raw.githubusercontent.com' && parts.slice(3).every(p => p && p !== '..' && !/[%?#]/.test(p)) && /^[a-f0-9]{40}$/.test(parts[5]) && url.toLowerCase().endsWith('.md');
}
export function escapeHtml(value) { return String(value).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
