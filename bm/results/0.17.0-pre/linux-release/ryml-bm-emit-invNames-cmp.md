## emit benchmark: invNames

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-invNames-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-invNames-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: invNames

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-invNames-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-invNames-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invNames: MB/s](./ryml-bm-emit-invNames-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-invNames-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-invNames: CPU time](./ryml-bm-emit-invNames-cmp-cpu_time_ms.png)](./ryml-bm-emit-invNames-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                                   emit benchmark: invNames                                   |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  635.15 |  89.80x | 8879.76% |         43.62 |       0.01x |     -98.89% |
| ryml.tree         |  656.06 |  92.75x | 9175.41% |         42.23 |       0.01x |     -98.92% |
| fyaml_str_reserve |   19.79 |   2.80x |  179.85% |       1399.77 |       0.36x |     -64.27% |
| fyaml_str         |   19.77 |   2.80x |  179.56% |       1401.23 |       0.36x |     -64.23% |
| fyaml_ostream     |   19.36 |   2.74x |  173.74% |       1431.04 |       0.37x |     -63.47% |
| yamlcpp_          |    7.07 |   1.00x |    0.00% |       3917.31 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

