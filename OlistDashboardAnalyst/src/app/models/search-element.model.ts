import { searchOption } from "./dashboard.model"


export function limit(value:number):searchOption{
    return {name:'per_page',value:value}
}

export function subjectId(value: string): searchOption {
  return { name: 'subjectId', value: value }
}

export function Code(value: string): searchOption {
  return { name: 'Code', value: value }
}

export function PhoneNumber(value: string): searchOption {
  return { name: 'PhoneNumber', value: value }
}


export function Start(value: string): searchOption {
  return { name: 'Start', value: value }
}

export function StartDate(value: string): searchOption {
  return { name: 'Start', value: value }
}

export function GroupBy(value: string|null): searchOption {
  return { name: 'GroupBy', value: value }
}

export function End(value: string): searchOption {
  return { name: 'End', value: value }
}

export function EndDate(value: string): searchOption {
  return { name: 'End', value: value }
}
export function PlatformId(value: string): searchOption {
  return { name: 'PlatformId', value: value }
}

export function DistributorId(value: string): searchOption {
  return { name: 'DistributorId', value: value }
}

export function SellerId(value: string): searchOption {
  return { name: 'SellerId', value: value }
}
export function PlayerId(value: string): searchOption {
  return { name: 'PlayerId', value: value }
}

export function gameId(value: number): searchOption {
  return { name: 'gameId', value: value }
}
export function type(value: string): searchOption {
  return { name: 'type', value: value }
}

export function searchText(value: string): searchOption {
  return { name: 'searchText', value: value }
}
export function offset(value:number):searchOption{
    return {name:'offset',value:value}
}
export function sortBy(value:any):searchOption{
    return {name:'sort_by',value:value}
}
export function sort_direction(value:any):searchOption{
    return {name:'sort_direction',value:value}
}
export function search(value:any):searchOption{
    return {name:'search',value:value}
}
export function client(value:any):searchOption{
    return {name:'client_id',value:value}
}
export function initiator(value:any):searchOption{
    return {name:'initiator_id',value:value}
}
export function account(value:any):searchOption{
    return {name:'account_id',value:value}
}
export function minAmount(value:any):searchOption{
    return {name:'min_amount',value:value}
}
export function maxAmount(value:any):searchOption{
    return {name:'search',value:value}
}
export function state(value:any):searchOption{
    return {name:'state',value:value}
}
export function startDate(value:any):searchOption{
    return {name:'start_date',value:value}
}
export function endDate(value:any):searchOption{
    return {name:'end_date',value:value}
}
export function orgId(value:any):searchOption{
    return {name:'org_id',value:value}
}
export function Empty(value:any):searchOption{
    return {name:'empty',value:value}
}
export function searchBy(key:string,value:any):searchOption{
    return {name:key,value:value};
}
