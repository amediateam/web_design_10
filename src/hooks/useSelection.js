import {useState} from 'react';
export function useSelection(options){const [selected,setSelected]=useState(options[0]);return [selected,value=>{if(options.includes(value))setSelected(value)}]}