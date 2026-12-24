## emit benchmark: scalar_dquot_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-scalar_dquot_singleline-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-scalar_dquot_singleline-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: scalar_dquot_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-scalar_dquot_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-scalar_dquot_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_dquot_singleline: MB/s](./ryml-bm-emit-scalar_dquot_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-scalar_dquot_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-scalar_dquot_singleline: CPU time](./ryml-bm-emit-scalar_dquot_singleline-cmp-cpu_time_ms.png)](./ryml-bm-emit-scalar_dquot_singleline-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                           emit benchmark: scalar_dquot_singleline                            |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  643.47 |  70.77x | 6976.77% |          0.01 |       0.01x |     -98.59% |
| ryml.tree         |  738.82 |  81.25x | 8025.40% |          0.01 |       0.01x |     -98.77% |
| fyaml_str_reserve |  196.78 |  21.64x | 2064.11% |          0.02 |       0.05x |     -95.38% |
| fyaml_str         |  196.69 |  21.63x | 2063.18% |          0.02 |       0.05x |     -95.38% |
| fyaml_ostream     |  175.59 |  19.31x | 1831.13% |          0.03 |       0.05x |     -94.82% |
| yamlcpp_          |    9.09 |   1.00x |    0.00% |          0.53 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

